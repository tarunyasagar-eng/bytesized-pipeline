"""Compare narrator voices on the same passage with Qwen3-TTS (Apache-2.0: commercial use OK) on a Kaggle GPU.
A voice is either designed from a written description ("design": an original voice, nobody's clone) and then locked as a
reference for the narration, as a real video would do it, or one of the model's own speakers ("speaker" + "instruct").
Whisper transcribes every take so dropped or changed words show up.
usage: python pipeline/voice_audition.py projects/voice_audition [--slug bytesized-voice-audition] [--attach]"""
import argparse, json, os, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_scenes import kaggle, OWNER
ap = argparse.ArgumentParser(); ap.add_argument("project"); ap.add_argument("--slug", default="bytesized-voice-audition"); ap.add_argument("--attach", action="store_true"); a = ap.parse_args()
cfg = json.load(open(os.path.join(a.project, "audition.json")))
SRC = r'''
import subprocess, sys, json, gc, time, traceback
import importlib.metadata as md
pins = []
for p in ("torch", "torchaudio", "torchvision"):      # keep Kaggle's own torch stack
    try: pins.append(f"{p}=={md.version(p)}")
    except md.PackageNotFoundError: pass
open("/tmp/pins.txt", "w").write("\n".join(pins)); print("pins", pins, flush=True)
pip = [sys.executable, "-m", "pip", "install", "-q"]
subprocess.run(pip + ["--no-deps", "qwen-tts==0.1.1"], check=True)
subprocess.run(pip + ["-c", "/tmp/pins.txt", "transformers==4.57.3", "accelerate==1.12.0", "librosa", "soundfile", "sox", "onnxruntime", "einops", "gradio"], check=True)
import torch, numpy as np, soundfile as sf
from qwen_tts import Qwen3TTSModel
C = json.loads(__CFG__); T0 = time.time()
log = lambda *x: print(f"[{(time.time()-T0)/60:.1f} min]", *x, flush=True)
load = lambda n: Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-" + n, device_map="cuda:0", dtype=torch.float32, attn_implementation="sdpa")
def free():
    gc.collect(); torch.cuda.empty_cache()
def save(name, wavs, sr):
    parts = []
    for w in wavs: parts += [np.asarray(w, np.float32), np.zeros(int(sr * 0.45), np.float32)]
    sf.write(f"/kaggle/working/{name}.wav", np.concatenate(parts), sr); log("saved", name)
T = C["text"]; V = C["voices"]; refs = {}
m = load("VoiceDesign"); log("design model loaded")
for n, v in V.items():
    if "design" not in v: continue
    try:
        torch.manual_seed(7); w, sr = m.generate_voice_design(text=C["ref_text"], language="English", instruct=v["design"])
        refs[n] = (w[0], sr); sf.write(f"/kaggle/working/ref_{n}.wav", w[0], sr); log("ref", n)
    except Exception: traceback.print_exc()
del m; free()
m = load("Base"); log("base model loaded")
for n, r in refs.items():
    try:
        torch.manual_seed(7); p = m.create_voice_clone_prompt(ref_audio=r, ref_text=C["ref_text"])
        out = []
        for t in T:
            w, sr = m.generate_voice_clone(text=t, language="English", voice_clone_prompt=p); out.append(w[0])
        save(n, out, sr)
    except Exception: traceback.print_exc()
del m; free()
if any("speaker" in v for v in V.values()):
    m = load("CustomVoice"); log("speaker model loaded")
    for n, v in V.items():
        if "speaker" not in v: continue
        try:
            torch.manual_seed(7); out = []
            for t in T:
                w, sr = m.generate_custom_voice(text=t, language="English", speaker=v["speaker"], instruct=v["instruct"]); out.append(w[0])
            save(n, out, sr)
        except Exception: traceback.print_exc()
    del m; free()
import glob, os, librosa
from transformers import pipeline
asr = pipeline("automatic-speech-recognition", "openai/whisper-small.en", device=0); heard = {}
for f in sorted(glob.glob("/kaggle/working/[A-Z]_*.wav")):
    y, _ = librosa.load(f, sr=16000); heard[os.path.basename(f)] = asr({"raw": y, "sampling_rate": 16000}, chunk_length_s=30, return_timestamps=True)["text"]
json.dump(heard, open("/kaggle/working/heard.json", "w"), indent=1); log("done", list(heard))
'''.replace("__CFG__", repr(json.dumps(cfg)))
compile(SRC, "tts.py", "exec")
ref = f"{OWNER}/{a.slug}"
if not a.attach:
    work = f"/tmp/kaggle_push_{a.slug}"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work); open(f"{work}/tts.py", "w").write(SRC)
    json.dump({"id": ref, "title": a.slug.replace("-", " ").title(), "code_file": "tts.py", "language": "python", "kernel_type": "script", "is_private": True,
               "enable_gpu": True, "enable_internet": True, "dataset_sources": [], "machine_shape": "NvidiaTeslaT4"}, open(f"{work}/kernel-metadata.json", "w"), indent=1)
    out = kaggle("kernels", "push", "-p", work); print(out[-200:], flush=True)
    if "error" in out.lower(): sys.exit("push rejected")
while True:
    time.sleep(60); st = kaggle("kernels", "status", ref, check=False); print(st.strip().splitlines()[-1], flush=True)
    if any(k in st for k in ("COMPLETE", "ERROR", "CANCEL")): break
kaggle("kernels", "output", ref, "-p", a.project, check=False)
print(sorted(os.listdir(a.project)))
