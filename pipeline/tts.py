"""Voiceover from projects/<name>/script.json: one TTS clip per segment, joined with exact pauses.
Writes vo.wav + words.json (word timings, segment start times).
usage: python pipeline/tts.py projects/<name> [--voice en-US-BrianNeural] [--expressive]
--expressive: each sentence is voiced on its own with its own energy (questions lift, short punchlines land slower,
hook lines push faster), with natural beats between sentences, a longer breath before each chapter, and level-matched clips."""
import argparse, asyncio, hashlib, json, os, re, subprocess, wave
import numpy as np, edge_tts
SR = 48000
async def synth(text, voice, rate, pitch):
    c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
    audio = b""; words = []
    async for ch in c.stream():
        if ch["type"] == "audio": audio += ch["data"]
        elif ch["type"] == "WordBoundary":
            words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-f", "s16le", "-ac", "1", "-ar", str(SR), "pipe:1"],
                         input=audio, capture_output=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32), words
HOOK = re.compile(r"\b(imagine|here's|wild|weird|weirder|twist|wait|secret|remember|guess|stranger|think about)\b", re.I)
def pieces(text):
    """split a segment into sentences / dramatic '...' beats, each with prosody + the pause after it"""
    t = text.replace("B.C.", "B·C·")
    parts = re.findall(r".+?(?:\.\.\.|[.!?]+(?=\s|$)|$)", t)
    out = []
    for p in (x.strip() for x in parts):
        if not p: continue
        p = p.replace("B·C·", "B.C."); n = len(p.split())
        rate, pitch, vol, pause = 10, 3, 0, 0.22                       # default: brisk and bright
        if HOOK.search(p): rate, pitch = 12, 6
        if p.endswith("?"): rate, pitch, pause = 7, 9, 0.45             # questions lift and hang for a beat
        elif p.endswith("!"): rate, pitch, vol, pause = 11, 10, 10, 0.3
        elif p.endswith("..."): pause = 0.5                             # suspense beat
        if n <= 4 and not p.endswith("?"): rate, pitch, pause = 2, 7, max(pause, 0.38)   # punchline: slower, lands
        out.append((p, f"{rate:+d}%", f"{pitch:+d}Hz", f"{vol:+d}%", pause))
    merged = []                                  # the service rejects some one-word inputs ("Fish."): voice runs of them together
    for p in out:
        if merged and len(p[0].split()) == 1 and len(merged[-1][0].split()) <= 3 and merged[-1][0].count(".") == len(merged[-1][0].split()):
            q = merged[-1]; merged[-1] = (q[0] + " " + p[0], q[1], q[2], q[3], p[4])
        else:
            merged.append(p)
    return merged
def norm_words(text):
    return [w for w in (re.sub(r"[^a-z0-9']", "", x.lower().replace("’", "'")).strip("'") for x in re.split(r"[\s\-—]+", text)) if w]
def words_match(text, ws, y=None):
    if norm_words(text) != norm_words(" ".join(w["w"] for w in ws)): return False
    if len(ws) >= 4:                                   # plausibility: natural speech here runs ~2.5-4.5 words/s
        span = ws[-1]["t"] + ws[-1]["d"] - ws[0]["t"]
        if len(ws) / max(span, 0.1) > 5.0: return False
    if y is not None and len(y) / SR < ws[-1]["t"] + ws[-1]["d"] - 0.05: return False   # audio must cover the words
    return True
async def synth_x(text, voice, rate, pitch, vol):
    c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, volume=vol, boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
    audio = b""; words = []
    async for ch in c.stream():
        if ch["type"] == "audio": audio += ch["data"]
        elif ch["type"] == "WordBoundary": words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-f", "s16le", "-ac", "1", "-ar", str(SR), "pipe:1"], input=audio, capture_output=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32), words
async def main_expressive(a, S, voice):
    out = [np.zeros(int(SR * 0.05), np.float32)]; t = 0.05; allw = []; seg_t = []
    for i, seg in enumerate(S["segments"]):
        if seg.get("ch") and i > 0:                                     # breath before a new chapter
            out.append(np.zeros(int(SR * 0.45), np.float32)); t += 0.45
        seg_t.append(round(t, 3))
        ps = pieces(seg["text"])
        for k, (txt, rate, pitch, vol, pause) in enumerate(ps):
            y = ws = None
            key = hashlib.sha1(json.dumps([txt, voice, rate, pitch, vol]).encode()).hexdigest()[:16]
            cdir = os.path.join(a.project, "tts_cache"); os.makedirs(cdir, exist_ok=True); cf = os.path.join(cdir, key)
            if os.path.exists(cf + ".json"):
                y = np.fromfile(cf + ".f32", np.float32); ws = json.load(open(cf + ".json"))
                if not words_match(txt, ws, y): y = ws = None                     # re-verify cached takes too
            for attempt in range(0 if ws else 16):                                   # never reuse a previous clip: verify every take
                try:
                    plain = attempt >= 10                                  # last resort: default prosody
                    yy, ww = await synth_x(txt, voice, "+8%" if plain else rate, "+0Hz" if plain else pitch, "+0%" if plain else vol)
                    if ww and words_match(txt, ww, yy): y, ws = yy, ww; break
                    print(f"  seg {i} take {attempt + 1}: spoken words don't match the text, retrying", flush=True)
                except Exception as e:
                    print(f"  seg {i} take {attempt + 1}: {e}", flush=True)
                await asyncio.sleep(min(20, 1.5 * 2 ** min(attempt, 4)))         # back off: the free service throttles bursts
            if ws is None: raise SystemExit(f"TTS failed for segment {i}: {txt!r} (nothing written)")
            if not os.path.exists(cf + ".json"): y.astype(np.float32).tofile(cf + ".f32"); json.dump(ws, open(cf + ".json", "w"))
            await asyncio.sleep(0.4)                                   # gentle pacing between requests
            st = max(0.0, ws[0]["t"] - 0.04); en = min(len(y) / SR, ws[-1]["t"] + ws[-1]["d"] + 0.12)
            clip = y[int(st * SR):int(en * SR)].copy()
            rms = np.sqrt(np.mean(clip ** 2)) + 1e-6; clip *= min(3.0, 3200 / rms) * (1.08 if vol != "+0%" else 1.0)
            clip = np.clip(clip, -32000, 32000)
            f = int(SR * 0.01); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
            allw += [{"t": round(t + w["t"] - st, 3), "d": round(w["d"], 3), "w": w["w"], "seg": i} for w in ws]
            gap = pause if k < len(ps) - 1 else max(pause, seg.get("pause", 0.3))
            out += [clip, np.zeros(int(SR * gap), np.float32)]; t += len(clip) / SR + gap
    for i, seg in enumerate(S["segments"]):                            # final check: every line spoken once, in order
        if norm_words(seg["text"]) != norm_words(" ".join(w["w"] for w in allw if w["seg"] == i)):
            raise SystemExit(f"voiceover check failed at segment {i}; nothing written")
    with wave.open(os.path.join(a.project, "vo.wav"), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(np.concatenate(out).astype(np.int16).tobytes())
    json.dump({"seg_t": seg_t, "words": allw, "total": t}, open(os.path.join(a.project, "words.json"), "w"))
    print(f"{len(S['segments'])} segments, {len(allw)} words, {t/60:.2f} min (expressive, {voice}); every line verified")
def kokoro_speed(txt):
    """dynamic pacing: explanations move quickly, the moments that matter slow down"""
    n = len(txt.split())
    if txt.endswith("?"): return 1.04                     # questions: give the viewer a second
    if n <= 4: return 0.95                                # punchlines / beats: slow, land them
    if txt.endswith("..."): return 1.0                    # suspense
    if HOOK.search(txt): return 1.10                      # hooks: energetic but clear
    if re.search(r"\b(hundred|thousand|million|billion|trillion|percent|kilograms|tonnes)\b", txt, re.I): return 1.08   # numbers: clarity
    return 1.22 if n >= 14 else 1.16 if n >= 8 else 1.10  # explanation: keep it moving
def main_kokoro(a, S, voice):
    """offline Kokoro-82M (Apache-2.0) voice: no network, so no truncated or repeated clips. Same pieces/pauses as --expressive.
    Kokoro gives no word timings, so caption timing spreads each sentence's words over its trimmed audio by syllable weight."""
    from kokoro_onnx import Kokoro
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    k = Kokoro(os.path.join(root, "assets/tts/kokoro-v1.0.onnx"), os.path.join(root, "assets/tts/voices-v1.0.bin"))
    vname = voice
    if "+" in voice:   # blend, e.g. "am_michael:0.6+am_onyx:0.4" (the owner's deeper voice, 2026-12-07)
        parts = [v.split(":") for v in voice.split("+")]
        voice = sum(k.get_voice_style(n) * float(w) for n, w in parts)
    out = [np.zeros(int(SR * 0.05), np.float32)]; t = 0.05; allw = []; seg_t = []
    for i, seg in enumerate(S["segments"]):
        if seg.get("ch") and i > 0: out.append(np.zeros(int(SR * 0.45), np.float32)); t += 0.45
        seg_t.append(round(t, 3)); ps = pieces(seg["text"])
        for j, (txt, rate, pitch, vol, pause) in enumerate(ps):
            y, sr = k.create(txt, voice=voice, speed=min(1.45, kokoro_speed(txt) * a.pace), lang="en-us")
            y = np.interp(np.arange(0, len(y), sr / SR), np.arange(len(y)), y).astype(np.float32) * 32767
            loud = np.where(np.abs(y) > 0.02 * np.abs(y).max())[0]
            if len(loud) == 0: raise SystemExit(f"silent clip at segment {i}: {txt!r}")
            clip = y[max(0, loud[0] - int(0.03 * SR)):loud[-1] + int(0.08 * SR)].copy()
            n_words = len(txt.split()); dur = len(clip) / SR
            if n_words >= 4 and not (1.2 <= n_words / dur <= 6.0): raise SystemExit(f"implausible pace at segment {i}: {txt!r}")
            rms = np.sqrt(np.mean(clip ** 2)) + 1e-6; clip = np.clip(clip * min(4.0, 3200 / rms) * (1.08 if vol != "+0%" else 1.0), -32000, 32000)
            f = int(SR * 0.01); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
            toks = txt.split(); wts = [max(1, len(re.findall(r"[aeiouy]+", w.lower()))) + 0.3 for w in toks]; c = 0.0; tot = sum(wts)
            for w, wt in zip(toks, wts):
                allw.append({"t": round(t + dur * c / tot, 3), "d": round(dur * wt / tot * 0.9, 3), "w": w.strip('.,!?;:"'), "seg": i}); c += wt
            gap = pause if j < len(ps) - 1 else max(pause, seg.get("pause", 0.3))
            out += [clip, np.zeros(int(SR * gap), np.float32)]; t += dur + gap
    for i, seg in enumerate(S["segments"]):
        if norm_words(seg["text"]) != norm_words(" ".join(w["w"] for w in allw if w["seg"] == i)):
            raise SystemExit(f"voiceover check failed at segment {i}; nothing written")
    with wave.open(os.path.join(a.project, "vo.wav"), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(np.concatenate(out).astype(np.int16).tobytes())
    json.dump({"seg_t": seg_t, "words": allw, "total": t}, open(os.path.join(a.project, "words.json"), "w"))
    print(f"{len(S['segments'])} segments, {len(allw)} words, {t/60:.2f} min (kokoro {vname}); every line verified")
async def main():
    ap = argparse.ArgumentParser(); ap.add_argument("project"); ap.add_argument("--voice")
    ap.add_argument("--rate", default="+9%"); ap.add_argument("--pitch", default="+2Hz")
    ap.add_argument("--expressive", action="store_true"); ap.add_argument("--engine", default="edge", choices=["edge", "kokoro"])
    ap.add_argument("--pace", type=float, default=1.0, help="kokoro: overall pace multiplier (Shorts use ~1.08)")
    a = ap.parse_args()
    S = json.load(open(os.path.join(a.project, "script.json")))
    voice = a.voice or S.get("voice", "en-US-BrianNeural")
    if a.engine == "kokoro": return main_kokoro(a, S, a.voice or "am_michael")
    if a.expressive: return await main_expressive(a, S, voice)
    out = [np.zeros(int(SR * 0.05), np.float32)]; t = 0.05; allw = []; seg_t = []
    for i, seg in enumerate(S["segments"]):
        for attempt in range(3):
            try:
                y, ws = await synth(seg["text"], voice, a.rate, a.pitch); break
            except Exception as e:
                print("retry", i, e); await asyncio.sleep(2)
        st = max(0.0, ws[0]["t"] - 0.04); en = min(len(y) / SR, ws[-1]["t"] + ws[-1]["d"] + 0.12)
        clip = y[int(st * SR):int(en * SR)].copy()
        f = int(SR * 0.01); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
        seg_t.append(round(t, 3))
        allw += [{"t": round(t + w["t"] - st, 3), "d": round(w["d"], 3), "w": w["w"], "seg": i} for w in ws]
        pause = seg.get("pause", 0.3)
        out += [clip, np.zeros(int(SR * pause), np.float32)]; t += len(clip) / SR + pause
    with wave.open(os.path.join(a.project, "vo.wav"), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(np.concatenate(out).astype(np.int16).tobytes())
    json.dump({"seg_t": seg_t, "words": allw, "total": t}, open(os.path.join(a.project, "words.json"), "w"))
    print(f"{len(S['segments'])} segments, {len(allw)} words, {t/60:.2f} min")
if __name__ == "__main__":
    asyncio.run(main())
