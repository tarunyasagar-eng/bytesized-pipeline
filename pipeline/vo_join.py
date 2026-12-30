"""Join checked voice takes into vo.wav + words.json: chapter breath, pauses, level matching, caption timing.
Used by chatterbox_vo.py and qwen_vo.py."""
import difflib, json, os, re, subprocess, sys, wave
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spoken_check import norm
SR = 48000
def _load(path, tempo):
    """mono float at SR; tempo > 1 speaks faster at the same pitch"""
    af = ["-af", f"atempo={tempo}"] if abs(tempo - 1) > 1e-3 else []
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, *af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "pipe:1"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def _timing(toks, txt, hw, dur):
    """(start, length) of every script word, from the words the speech-to-text heard"""
    if len(hw) == len(toks) and len(norm(txt)) == len(toks): return [(min(h["t"], dur), max(0.05, h["d"])) for h in hw]   # 1:1
    sn = [norm(w)[0] if norm(w) else "" for w in toks]; hn = [norm(h["w"])[0] if norm(h["w"]) else "" for h in hw]
    tt = [None] * len(toks); dd = [None] * len(toks)
    for blk in difflib.SequenceMatcher(None, sn, hn, autojunk=False).get_matching_blocks():
        for q in range(blk.size): tt[blk.a + q] = min(hw[blk.b + q]["t"], dur); dd[blk.a + q] = max(0.05, hw[blk.b + q]["d"])
    known = [q for q in range(len(toks)) if tt[q] is not None]
    if not known:                                                          # nothing lines up: spread by syllables
        wts = [max(1, len(re.findall(r"[aeiouy]+", w.lower()))) + 0.3 for w in toks]; c = 0.0; res = []
        for wt in wts: res.append((dur * c / sum(wts), dur * wt / sum(wts) * 0.9)); c += wt
        return res
    for q in range(len(toks)):                                              # e.g. "1845" vs "eighteen forty-five": fill in between
        if tt[q] is None:
            lo = max([z for z in known if z < q], default=None); hi = min([z for z in known if z > q], default=None)
            t0 = tt[lo] + dd[lo] if lo is not None else 0.0; t1 = max(t0, tt[hi]) if hi is not None else dur
            nl = lo if lo is not None else -1; nh = hi if hi is not None else len(toks)
            step = (t1 - t0) / (nh - nl - 1); tt[q] = t0 + step * (q - nl - 1); dd[q] = max(0.05, step * 0.9)
    return list(zip(tt, dd))
def join(project, S, takes, label, breathe=True, tempo=1.0, gaps=(0.4, 0.5, 0.62)):
    """takes: one list per segment of (text, pause after, wav path, heard words [{w,t,d}]).
    breathe: pause between segments follows its last punctuation: gaps = (plain, "!", "?" or "...")"""
    out = [np.zeros(int(SR * 0.05), np.float32)]; t = 0.05; allw = []; seg_t = []
    for i, (seg, row) in enumerate(zip(S["segments"], takes)):
        if seg.get("ch") and i > 0: out.append(np.zeros(int(SR * 0.45), np.float32)); t += 0.45
        seg_t.append(round(t, 3))
        for j, (txt, pause, path, heard) in enumerate(row):
            clip = _load(path, tempo) * 32767; hw = [{"w": h["w"], "t": h["t"] / tempo, "d": h["d"] / tempo} for h in heard]
            rms = np.sqrt(np.mean(clip ** 2)) + 1e-6; clip = np.clip(clip * min(4.0, 3200 / rms) * (1.08 if txt.endswith("!") else 1.0), -32000, 32000)
            f = int(SR * 0.01); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
            dur = len(clip) / SR; toks = txt.split(); tm = _timing(toks, txt, hw, dur)
            last = tm[-1][0]; tm[-1] = (last, max(0.05, dur - 0.05 - last))   # the last word ends with the sound, so nothing is placed over it
            for w, (tq, dq) in zip(toks, tm): allw.append({"t": round(t + tq, 3), "d": round(dq, 3), "w": w.strip('.,!?;:"'), "seg": i})
            gap = pause if j < len(row) - 1 else max(pause, seg.get("pause", 0.3))
            if breathe and j == len(row) - 1:
                gap = max(seg.get("pause", 0), gaps[2] if txt.endswith(("?", "...")) else gaps[1] if txt.endswith("!") else gaps[0])
            out += [clip, np.zeros(int(SR * gap), np.float32)]; t += dur + gap
    for i, seg in enumerate(S["segments"]):
        if norm(seg["text"]) != norm(" ".join(w["w"] for w in allw if w["seg"] == i)): sys.exit(f"voiceover check failed at segment {i}; nothing written")
    with wave.open(os.path.join(project, "vo.wav"), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(np.concatenate(out).astype(np.int16).tobytes())
    json.dump({"seg_t": seg_t, "words": allw, "total": t, "voice": label}, open(os.path.join(project, "words.json"), "w"))
    print(f"{len(S['segments'])} segments, {len(allw)} words, {t/60:.2f} min ({label}); every line verified by speech-to-text")
