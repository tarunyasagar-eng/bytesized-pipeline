"""The channel voice (owner's pick, 2026-12-30: "dry storyteller"): Qwen3-TTS 1.7B (Apache-2.0) on a Kaggle GPU.
It is an original voice designed from a written description, not a copy of any person; assets/voice_refs/dry_storyteller.flac
(+ .txt, its words) keeps it the same in every video. Every line of script.json is voiced whole. Whisper transcribes every take; only
takes that say exactly the script's words count, and of those the one closest to the voice's usual pitch and pace is used.
Several projects (e.g. all Shorts of a week) go through one GPU run.
usage: python pipeline/qwen_vo.py projects/<a> [projects/<b> ...] [--slug bytesized-qwen-vo] [--attach] [--tempo 1.0] [--redo]
       python pipeline/qwen_vo.py projects/<a> --join          (no GPU: rebuild vo.wav from takes already downloaded)
A name the voice says wrong goes in assets/voice_refs/say.json. Speech-to-text often writes the right spelling anyway, so check
new names by ear or with a spectrogram.
--redo voices only the lines that have no good take yet; --only 003,007 voices those lines again."""
import argparse, base64, glob, hashlib, json, os, shutil, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_scenes import kaggle, OWNER
from spoken_check import same_words
from vo_join import join
HERE = os.path.dirname(os.path.abspath(__file__)); REFS = os.path.join(os.path.dirname(HERE), "assets", "voice_refs")
ap = argparse.ArgumentParser(); ap.add_argument("projects", nargs="+"); ap.add_argument("--slug", default="bytesized-qwen-vo")
ap.add_argument("--ref", default="dry_storyteller"); ap.add_argument("--attach", action="store_true"); ap.add_argument("--join", action="store_true")
ap.add_argument("--redo", action="store_true"); ap.add_argument("--only", default="", help="segment numbers to voice again"); ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--tempo", type=float, default=1.0); ap.add_argument("--short", action="store_true", help="Shorts: tighter pauses between lines")
ap.add_argument("--keep", type=int, default=3); ap.add_argument("--tries", type=int, default=8); a = ap.parse_args()
names = {os.path.basename(os.path.abspath(p)): os.path.abspath(p) for p in a.projects}
Sc = {n: json.load(open(os.path.join(p, "script.json"))) for n, p in names.items()}
sha = lambda t: hashlib.sha1(t.encode()).hexdigest()[:8]
SAY = json.load(open(os.path.join(REFS, "say.json")))   # names the voice gets wrong -> how to spell them for it (captions keep the real name)
def say(t):
    for w, how in SAY.items(): t = t.replace(w, how)
    return t
items = [{"k": f"{n}__{i:03d}_{sha(say(g['text']))}", "text": g["text"], "say": say(g["text"])} for n in names for i, g in enumerate(Sc[n]["segments"])]
def takes(k):
    """good takes of a line, checked with the current spoken_check rules"""
    n = k.split("__")[0]; it = next(it for it in items if it["k"] == k); text = it["text"]; res = []
    for j in sorted(glob.glob(os.path.join(names[n], "qwen_vo", k + "_*.json"))):
        m = json.load(open(j)); nw = len(text.split())
        if (same_words(text, m["heard"]) or same_words(it["say"], m["heard"])) and (nw < 4 or 1.2 <= nw / m["dur"] <= 6.0): res.append(dict(m, path=j[:-5] + ".flac"))
    return res
if not a.join:
    todo = items
    if a.redo: todo = [it for it in items if not takes(it["k"])]
    if a.only: todo = [it for it in items if it["k"].split("__")[1][:3] in a.only.split(",")]
    if not todo: sys.exit("nothing to voice")
    print(len(todo), "lines,", sum(len(it["text"].split()) for it in todo), "words", flush=True)
    SRC = r'''
import subprocess, sys, json, os, time, io, base64, traceback
import importlib.metadata as md
pins = []
for p in ("torch", "torchaudio", "torchvision"):      # keep Kaggle's own torch stack
    try: pins.append(f"{p}=={md.version(p)}")
    except md.PackageNotFoundError: pass
open("/tmp/pins.txt", "w").write("\n".join(pins)); print("pins", pins, flush=True)
pip = [sys.executable, "-m", "pip", "install", "-q"]
subprocess.run(pip + ["--no-deps", "qwen-tts==0.1.1"], check=True)
subprocess.run(pip + ["-c", "/tmp/pins.txt", "transformers==4.57.3", "accelerate==1.12.0", "librosa", "soundfile", "sox", "onnxruntime", "einops", "gradio"], check=True)
import torch, numpy as np, soundfile as sf, librosa
from qwen_tts import Qwen3TTSModel
from transformers import pipeline
open("/tmp/spoken_check.py", "w").write(__CHECK__); sys.path.insert(0, "/tmp")
from spoken_check import same_words
C = json.loads(__CFG__); T0 = time.time(); OUT = "/kaggle/working/vo"; os.makedirs(OUT, exist_ok=True)
log = lambda *x: print(f"[{(time.time()-T0)/60:.1f} min]", *x, flush=True)
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cuda:0", dtype=torch.float32, attn_implementation="sdpa")
ry, rsr = sf.read(io.BytesIO(base64.b64decode(C["ref"])), dtype="float32")
prompt = m.create_voice_clone_prompt(ref_audio=(ry, rsr), ref_text=C["ref_text"])
asr = pipeline("automatic-speech-recognition", model="openai/whisper-small.en", device="cuda:0", torch_dtype=torch.float16)
log("models loaded"); bad = []
for n, it in enumerate(C["items"]):
    good = 0; nw = len(it["text"].split())
    for tr in range(C["tries"]):
        if good >= C["keep"]: break
        try:
            seed = C["seed"] + 7 + 7919 * tr; torch.manual_seed(seed)
            w, sr = m.generate_voice_clone(text=it["say"], language="English", voice_clone_prompt=prompt, max_new_tokens=int(12.5 * (nw / 1.5 + 5)))
            w = np.asarray(w[0], np.float32); nz = np.where(np.abs(w) > 0.02 * np.abs(w).max())[0]
            if len(nz) == 0: continue
            w = w[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]; y16 = librosa.resample(w, orig_sr=sr, target_sr=16000)
            r = asr({"raw": y16, "sampling_rate": 16000}, return_timestamps="word"); heard = r["text"].strip()
            words = [{"w": c["text"].strip(), "t": float(c["timestamp"][0] or 0), "d": float((c["timestamp"][1] or c["timestamp"][0] or 0) - (c["timestamp"][0] or 0))} for c in r.get("chunks", [])]
            f0 = librosa.yin(y16, fmin=60, fmax=300, sr=16000); e = librosa.feature.rms(y=y16, hop_length=512)[0][:len(f0)]
            pitch = float(np.median(f0[:len(e)][e > 0.3 * e.max()]))
            quiet = 0; run = 0
            for q in librosa.feature.rms(y=y16, frame_length=640, hop_length=320)[0] < 0.02 * np.abs(y16).max():
                run = run + 1 if q else 0; quiet = max(quiet, run)
            ok = same_words(it["text"], heard) or same_words(it["say"], heard); good += ok
            sf.write(f"{OUT}/{it['k']}_{seed}.flac", w, sr)
            json.dump({"heard": heard, "words": words, "dur": len(w) / sr, "pitch": pitch, "quiet": quiet * 0.02, "seed": seed}, open(f"{OUT}/{it['k']}_{seed}.json", "w"))
            if not ok: print(f"retry {it['k']} try {tr}: {heard!r}", flush=True)
        except Exception: traceback.print_exc()
    if not good: bad.append(it["k"]); print(f"FAILED {it['k']}: {it['text']!r}", flush=True)
    if n % 5 == 0: log(f"{n+1}/{len(C['items'])}")
json.dump({"failed": bad}, open(f"{OUT}/summary.json", "w")); log("done; failed:", bad)
'''.replace("__CHECK__", repr(open(os.path.join(HERE, "spoken_check.py")).read())).replace("__CFG__", repr(json.dumps({"items": todo, "keep": a.keep, "tries": a.tries, "seed": a.seed,
        "ref": base64.b64encode(open(os.path.join(REFS, a.ref + ".flac"), "rb").read()).decode(), "ref_text": open(os.path.join(REFS, a.ref + ".txt")).read().strip()})))
    compile(SRC, "vo.py", "exec"); ref = f"{OWNER}/{a.slug}"
    if not a.attach:
        work = f"/tmp/kaggle_push_{a.slug}"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work); open(f"{work}/vo.py", "w").write(SRC)
        json.dump({"id": ref, "title": a.slug.replace("-", " ").title(), "code_file": "vo.py", "language": "python", "kernel_type": "script", "is_private": True,
                   "enable_gpu": True, "enable_internet": True, "dataset_sources": [], "machine_shape": "NvidiaTeslaT4"}, open(f"{work}/kernel-metadata.json", "w"), indent=1)
        out = kaggle("kernels", "push", "-p", work); print(out[-200:], flush=True)
        if "error" in out.lower(): sys.exit("push rejected")
    while True:
        time.sleep(90); st = kaggle("kernels", "status", ref, check=False); print(st.strip().splitlines()[-1], flush=True)
        if any(k in st for k in ("COMPLETE", "ERROR", "CANCEL")): break
    dl = f"/tmp/kaggle_out_{a.slug}"; shutil.rmtree(dl, ignore_errors=True); os.makedirs(dl); kaggle("kernels", "output", ref, "-p", dl, check=False)
    got = [f for f in glob.glob(dl + "/**/*", recursive=True) if "__" in os.path.basename(f) and f.endswith((".flac", ".json"))]
    if not got: sys.exit(f"no output from {ref}; see the log in {dl}")
    for f in got:
        n = os.path.basename(f).split("__")[0]
        if n in names: os.makedirs(os.path.join(names[n], "qwen_vo"), exist_ok=True); shutil.copy(f, os.path.join(names[n], "qwen_vo"))
allt = {it["k"]: takes(it["k"]) for it in items}
bad = [k for k, v in allt.items() if not v]
if bad: print("no good take:", bad, "(run again with --redo --seed 1000)")
every = [(x, len(next(it["text"] for it in items if it["k"] == k).split())) for k, v in allt.items() for x in v]
ref_pitch = 0.0 if not every else float(np.median([x["pitch"] for x, _ in every])); ref_pace = 0.0 if not every else float(np.median([n / x["dur"] for x, n in every]))
def score(x, nw):
    """distance from the voice's usual pitch and pace, plus a penalty for a long hole in the line"""
    return abs(np.log2(x["pitch"] / ref_pitch)) * 3 + abs(np.log2(nw / x["dur"] / ref_pace)) + 2 * max(0.0, x["quiet"] - 0.8)
for n, p in names.items():
    ks = [it for it in items if it["k"].startswith(n + "__")]
    if any(it["k"] in bad for it in ks): print(n, "skipped: lines missing"); continue
    pick = [min(allt[it["k"]], key=lambda x: score(x, len(it["text"].split()))) for it in ks]
    join(p, Sc[n], [[(it["text"], 0.3, x["path"], x["words"])] for it, x in zip(ks, pick)], f"qwen3-tts {a.ref}", tempo=a.tempo, gaps=(0.28, 0.35, 0.45) if a.short else (0.4, 0.5, 0.62))
    print("  pitch", [round(x["pitch"]) for x in pick], "pace", [round(len(it["text"].split()) / x["dur"] * 60) for it, x in zip(ks, pick)])
if bad: sys.exit(1)
