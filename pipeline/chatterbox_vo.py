"""Full voiceover with Chatterbox (Resemble AI, MIT licence) on a Kaggle GPU, with the script-vs-spoken-words check.
Each sentence/beat from tts.pieces() is voiced on its own; Whisper transcribes every take on the GPU and a take is
kept only if it says exactly the script's words (pipeline/spoken_check.py). Failed takes are retried with new seeds.
Locally the takes are joined with the same pauses as the Kokoro path, and vo.wav + words.json are written only if
every line passed.
--chunk segment voices each whole script segment in one take (connected, natural intonation; pauses follow the
punctuation) instead of one take per sentence. --ref clones the voice of a reference clip (e.g. a Kokoro blend).
usage: python pipeline/chatterbox_vo.py projects/<name> [--ex 0.5 --cfg 0.5] [--chunk segment] [--ref ref.wav --tag deep]
       [--slug bytesized-chatterbox-vo] [--attach]"""
import argparse, base64, difflib, json, os, re, shutil, sys, time, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_scenes import kaggle, OWNER
from tts import pieces, SR
from spoken_check import same_words, norm
ap = argparse.ArgumentParser(); ap.add_argument("project"); ap.add_argument("--ex", type=float, default=0.5); ap.add_argument("--cfg", type=float, default=0.5)
ap.add_argument("--tries", type=int, default=8); ap.add_argument("--redo", action="store_true", help="re-voice only the lines that failed last time"); ap.add_argument("--slug", default="bytesized-chatterbox-vo"); ap.add_argument("--attach", action="store_true")
ap.add_argument("--chunk", default="piece", choices=["piece", "segment"]); ap.add_argument("--ref", help="reference voice clip (wav)")
ap.add_argument("--tag", default="", help="suffix for the local output dir, so earlier takes are kept")
a = ap.parse_args()
S = json.load(open(os.path.join(a.project, "script.json")))
def chunks(text):
    """(text, pause after) for each take of a segment"""
    ps = pieces(text)
    if a.chunk == "piece": return [(p[0], p[4]) for p in ps]
    return [(" ".join(p[0] for p in ps), ps[-1][4])]
plan = [[c[0] for c in chunks(seg["text"])] for seg in S["segments"]]
items = [{"k": f"{i:03d}_{j:02d}", "text": t} for i, ps in enumerate(plan) for j, t in enumerate(ps)]
MAIN = os.path.join(os.path.abspath(a.project), "chatterbox_vo" + (f"_{a.tag}" if a.tag else ""))   # absolute: the Kaggle CLI runs from /tmp
def vo_dir(d): return next((r for r, _, fs in os.walk(d) if "summary.json" in fs), None)
def passed(vd, it):
    j = os.path.join(vd, it["k"] + ".json")
    return os.path.exists(j) and same_words(it["text"], json.load(open(j))["heard"])
if a.redo:
    old_vd = vo_dir(MAIN)
    if not old_vd: sys.exit("nothing to redo: no earlier chatterbox_vo output")
    items = [it for it in items if not passed(old_vd, it)]; print(f"redo {len(items)} lines:", [it["k"] for it in items])
    if not items: print("nothing to redo")
CHECK = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spoken_check.py")).read()
SRC = r'''
import subprocess, sys, json, os, time
import importlib.metadata as md
pins = []
for p in ("torch", "torchaudio", "torchvision"):
    try: pins.append(f"{p}=={md.version(p)}")
    except md.PackageNotFoundError: pass
open("/tmp/pins.txt", "w").write("\n".join(pins)); print("pins", pins, flush=True)
pip = [sys.executable, "-m", "pip", "install", "-q"]
subprocess.run(pip + ["--no-deps", "chatterbox-tts"], check=True)
subprocess.run(pip + ["-c", "/tmp/pins.txt", "librosa==0.11.0", "s3tokenizer", "transformers==5.2.0", "diffusers==0.29.0", "resemble-perth",
                      "conformer==0.3.2", "safetensors==0.5.3", "spacy-pkuseg", "pykakasi==2.3.0", "pyloudnorm", "omegaconf"], check=True)
import torch, numpy as np, soundfile as sf, librosa
from chatterbox.tts import ChatterboxTTS
from transformers import pipeline
open("/tmp/spoken_check.py", "w").write(__CHECK__); sys.path.insert(0, "/tmp")
from spoken_check import same_words
ITEMS = json.loads(r"""__ITEMS__"""); EX, CFG, TRIES = __EX__, __CFG__, __TRIES__
OUT = "/kaggle/working/vo"; os.makedirs(OUT, exist_ok=True)
m = ChatterboxTTS.from_pretrained(device="cuda")
REF = __REF__
if REF:
    import base64; open("/tmp/ref.flac", "wb").write(base64.b64decode(REF)); m.prepare_conditionals("/tmp/ref.flac", exaggeration=EX); print("reference voice loaded", flush=True)
asr = pipeline("automatic-speech-recognition", model="openai/whisper-small.en", device="cuda:0", torch_dtype=torch.float16)
bad = []; t0 = time.time()
for n, it in enumerate(ITEMS):
    ok = False
    for tr in range(TRIES):
        torch.manual_seed(1000 + 7919 * tr)
        w = m.generate(it["text"], exaggeration=EX, cfg_weight=CFG).squeeze(0).cpu().numpy().astype(np.float32)
        nz = np.where(np.abs(w) > 0.02 * np.abs(w).max())[0]
        if len(nz) == 0: continue
        w = w[max(0, nz[0] - int(0.03 * m.sr)): nz[-1] + int(0.08 * m.sr)]
        y16 = librosa.resample(w, orig_sr=m.sr, target_sr=16000)
        r = asr({"raw": y16, "sampling_rate": 16000}, return_timestamps="word")
        heard = r["text"].strip()
        words = [{"w": c["text"].strip(), "t": float(c["timestamp"][0] or 0), "d": float((c["timestamp"][1] or c["timestamp"][0] or 0) - (c["timestamp"][0] or 0))} for c in r.get("chunks", [])]
        nw = len(it["text"].split()); dur = len(w) / m.sr
        pace_ok = nw < 4 or 1.2 <= nw / dur <= 6.0
        if same_words(it["text"], heard) and pace_ok:
            sf.write(f"{OUT}/{it['k']}.wav", w, m.sr)
            json.dump({"heard": heard, "words": words, "try": tr}, open(f"{OUT}/{it['k']}.json", "w")); ok = True; break
        print(f"retry {it['k']} try {tr}: {heard!r}", flush=True)
    if not ok:
        bad.append(it["k"]); print(f"FAILED {it['k']}: {it['text']!r}", flush=True)
        if len(nz): sf.write(f"{OUT}/{it['k']}.wav", w, m.sr); json.dump({"heard": heard, "words": words, "try": tr, "failed": True}, open(f"{OUT}/{it['k']}.json", "w"))
    if n % 10 == 0: print(f"{n+1}/{len(ITEMS)} {time.time()-t0:.0f}s", flush=True)
json.dump({"failed": bad, "sr": m.sr}, open(f"{OUT}/summary.json", "w")); print("done; failed:", bad, flush=True)
'''.replace("__CHECK__", repr(CHECK)).replace("__ITEMS__", json.dumps(items)).replace("__EX__", repr(a.ex)).replace("__CFG__", repr(a.cfg)).replace("__TRIES__", str(a.tries)).replace("__REF__", repr(base64.b64encode(open(a.ref, "rb").read()).decode() if a.ref else ""))

ref = f"{OWNER}/{a.slug}"
if not a.attach:
    work = f"/tmp/kaggle_push_{a.slug}"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    open(f"{work}/vo.py", "w").write(SRC)
    json.dump({"id": ref, "title": a.slug.replace("-", " ").title(), "code_file": "vo.py", "language": "python", "kernel_type": "script",
               "is_private": True, "enable_gpu": True, "enable_internet": True, "dataset_sources": [], "machine_shape": "NvidiaTeslaT4"},
              open(f"{work}/kernel-metadata.json", "w"), indent=1)
    out = kaggle("kernels", "push", "-p", work); print(out[-200:])
    if "error" in out.lower(): sys.exit("push rejected")
for _ in range(400):
    st = kaggle("kernels", "status", ref, check=False); print(st.strip().splitlines()[-1], flush=True)
    if any(k in st for k in ("COMPLETE", "ERROR", "CANCEL")): break
    time.sleep(180)   # 30 s polling hit Kaggle API 429s (2026-12-07)
dl = MAIN + ("_redo" if a.redo else ""); shutil.rmtree(dl, ignore_errors=True); os.makedirs(dl)
kaggle("kernels", "output", ref, "-p", dl, check=False)
got = vo_dir(dl)
if not got: sys.exit(f"no output from {ref}; see the log in {dl}")
if a.redo:   # merge the new passing takes into the main set
    vo = vo_dir(MAIN)
    for f in os.listdir(got):
        k = f.rsplit(".", 1)[0]
        if f != "summary.json" and any(it["k"] == k and passed(got, it) for it in items): shutil.copy(os.path.join(got, f), os.path.join(vo, f))
else:
    vo = got
all_items = [{"k": f"{i:03d}_{j:02d}", "text": t} for i, ps in enumerate(plan) for j, t in enumerate(ps)]
bad = [it["k"] for it in all_items if not passed(vo, it)]   # re-checked here with the current spoken_check rules
if bad: sys.exit(f"{len(bad)} lines never passed the spoken-words check: {bad}; nothing written (run again with --redo)")

# assemble exactly like the Kokoro path: chapter breath, per-piece pauses, level matching
import soundfile as sf
out = [np.zeros(int(SR * 0.05), np.float32)]; t = 0.05; allw = []; seg_t = []
for i, seg in enumerate(S["segments"]):
    if seg.get("ch") and i > 0: out.append(np.zeros(int(SR * 0.45), np.float32)); t += 0.45
    seg_t.append(round(t, 3)); ps = chunks(seg["text"])
    for j, (txt, pause) in enumerate(ps):
        k = f"{i:03d}_{j:02d}"; meta = json.load(open(os.path.join(vo, k + ".json")))
        if not same_words(txt, meta["heard"]): sys.exit(f"voiceover check failed at {k}; nothing written")
        y, sr = sf.read(os.path.join(vo, k + ".wav"), dtype="float32")
        clip = np.interp(np.arange(0, len(y), sr / SR), np.arange(len(y)), y).astype(np.float32) * 32767
        rms = np.sqrt(np.mean(clip ** 2)) + 1e-6; clip = np.clip(clip * min(4.0, 3200 / rms) * (1.08 if txt.endswith("!") else 1.0), -32000, 32000)
        f = int(SR * 0.01); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
        dur = len(clip) / SR; toks = txt.split(); hw = meta["words"]
        if len(hw) == len(toks) and len(norm(txt)) == len(toks):          # Whisper's word timings line up 1:1 with the script
            for w, h in zip(toks, hw):
                allw.append({"t": round(t + min(h["t"], dur), 3), "d": round(max(0.05, h["d"]), 3), "w": w.strip('.,!?;:"'), "seg": i})
        elif a.chunk == "segment" and hw:                                   # align heard words to the script, interpolate the rest
            sn = [norm(w)[0] if norm(w) else "" for w in toks]; hn = [norm(h["w"])[0] if norm(h["w"]) else "" for h in hw]
            tt = [None] * len(toks); dd = [None] * len(toks)
            for blk in difflib.SequenceMatcher(None, sn, hn, autojunk=False).get_matching_blocks():
                for q in range(blk.size): tt[blk.a + q] = min(hw[blk.b + q]["t"], dur); dd[blk.a + q] = max(0.05, hw[blk.b + q]["d"])
            known = [q for q in range(len(toks)) if tt[q] is not None]
            for q in range(len(toks)):
                if tt[q] is None:
                    lo = max([z for z in known if z < q], default=None); hi = min([z for z in known if z > q], default=None)
                    t0 = tt[lo] + dd[lo] if lo is not None else 0.0; t1 = tt[hi] if hi is not None else dur
                    nl = (lo if lo is not None else -1); nh = (hi if hi is not None else len(toks))
                    tt[q] = t0 + (t1 - t0) * (q - nl - 0.5) / (nh - nl - 1 + 1e-9); dd[q] = max(0.05, (t1 - t0) / (nh - nl - 1 + 1e-9) * 0.9)
            for w, tq, dq in zip(toks, tt, dd): allw.append({"t": round(t + tq, 3), "d": round(dq, 3), "w": w.strip('.,!?;:"'), "seg": i})
        else:                                                              # e.g. "1845" vs "eighteen forty-five": spread by syllables
            wts = [max(1, len(re.findall(r"[aeiouy]+", w.lower()))) + 0.3 for w in toks]; c = 0.0; tot = sum(wts)
            for w, wt in zip(toks, wts):
                allw.append({"t": round(t + dur * c / tot, 3), "d": round(dur * wt / tot * 0.9, 3), "w": w.strip('.,!?;:"'), "seg": i}); c += wt
        gap = pause if j < len(ps) - 1 else max(pause, seg.get("pause", 0.3))
        if a.chunk == "segment" and j == len(ps) - 1:                      # between segments: breathe like a storyteller
            gap = max(seg.get("pause", 0), 0.62 if txt.endswith(("?", "...")) else 0.5 if txt.endswith("!") else 0.4)
        out += [clip, np.zeros(int(SR * gap), np.float32)]; t += dur + gap
for i, seg in enumerate(S["segments"]):
    if norm(seg["text"]) != norm(" ".join(w["w"] for w in allw if w["seg"] == i)):
        sys.exit(f"voiceover check failed at segment {i}; nothing written")
with wave.open(os.path.join(a.project, "vo.wav"), "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(np.concatenate(out).astype(np.int16).tobytes())
json.dump({"seg_t": seg_t, "words": allw, "total": t, "voice": f"chatterbox ex{a.ex} cfg{a.cfg} {a.chunk}" + (f" ref {os.path.basename(a.ref)}" if a.ref else "")}, open(os.path.join(a.project, "words.json"), "w"))
print(f"{len(S['segments'])} segments, {len(allw)} words, {t/60:.2f} min (chatterbox ex{a.ex} cfg{a.cfg}); every line verified by speech-to-text")
