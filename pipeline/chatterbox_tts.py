"""Expressive voice test/production with Chatterbox (Resemble AI, MIT licence: commercial use OK) on a Kaggle GPU.
Each sentence is voiced separately; several emotion settings can be compared in one run.
usage: python pipeline/chatterbox_tts.py lines.json outdir [--settings 0.5:0.5 0.7:0.3 0.9:0.3] [--slug bytesized-chatterbox]
lines.json: ["sentence", "sentence", ...] (a "|" in a line = pause)"""
import argparse, json, os, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_scenes import kaggle, OWNER
ap = argparse.ArgumentParser(); ap.add_argument("lines"); ap.add_argument("out"); ap.add_argument("--settings", nargs="+", default=["0.5:0.5", "0.7:0.3", "0.9:0.3"])
ap.add_argument("--slug", default="bytesized-chatterbox"); ap.add_argument("--attach", action="store_true"); a = ap.parse_args()
lines = json.load(open(a.lines))
SRC = r'''
import subprocess, sys, json, os
# keep Kaggle's own torch/torchaudio/torchvision: chatterbox pins torch 2.6, which breaks the preinstalled torchvision
import importlib.metadata as md
pins = []
for p in ("torch", "torchaudio", "torchvision"):
    try: pins.append(f"{p}=={md.version(p)}")
    except md.PackageNotFoundError: pass
open("/tmp/pins.txt", "w").write("\n".join(pins)); print("pins", pins)
pip = [sys.executable, "-m", "pip", "install", "-q"]
subprocess.run(pip + ["--no-deps", "chatterbox-tts"], check=True)
subprocess.run(pip + ["-c", "/tmp/pins.txt", "librosa==0.11.0", "s3tokenizer", "transformers==5.2.0", "diffusers==0.29.0", "resemble-perth",
                      "conformer==0.3.2", "safetensors==0.5.3", "spacy-pkuseg", "pykakasi==2.3.0", "pyloudnorm", "omegaconf"], check=True)
import torch, torchaudio, numpy as np
from chatterbox.tts import ChatterboxTTS
LINES = json.loads(r"""__LINES__"""); SETS = json.loads(r"""__SETS__""")
m = ChatterboxTTS.from_pretrained(device="cuda")
for s in SETS:
    ex, cfg = map(float, s.split(":")); parts = []
    for ln in LINES:
        torch.manual_seed(7)
        w = m.generate(ln, exaggeration=ex, cfg_weight=cfg).squeeze(0).cpu().numpy()
        nz = np.where(np.abs(w) > 0.02 * np.abs(w).max())[0]; w = w[max(0, nz[0] - 600): nz[-1] + 2400]
        gap = 0.55 if ln.rstrip().endswith(("?", "...")) else 0.3 if len(ln.split()) > 4 else 0.45
        parts += [w, np.zeros(int(m.sr * gap), np.float32)]
    y = torch.from_numpy(np.concatenate(parts)).unsqueeze(0)
    torchaudio.save(f"/kaggle/working/chatterbox_ex{ex}_cfg{cfg}.wav", y, m.sr); print("done", s, flush=True)
'''.replace("__LINES__", json.dumps(lines)).replace("__SETS__", json.dumps(a.settings))
work = f"/tmp/kaggle_push_{a.slug}"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
open(f"{work}/tts.py", "w").write(SRC)
json.dump({"id": f"{OWNER}/{a.slug}", "title": a.slug.replace("-", " ").title(), "code_file": "tts.py", "language": "python", "kernel_type": "script",
           "is_private": True, "enable_gpu": True, "enable_internet": True, "dataset_sources": [], "machine_shape": "NvidiaTeslaT4"},
          open(f"{work}/kernel-metadata.json", "w"), indent=1)
out = "" if a.attach else kaggle("kernels", "push", "-p", work); print(out[-200:])
if "error" in out.lower(): sys.exit("push rejected")
ref = f"{OWNER}/{a.slug}"
for _ in range(400):
    time.sleep(30); st = kaggle("kernels", "status", ref, check=False); print(st.strip().splitlines()[-1], flush=True)
    if any(k in st for k in ("COMPLETE", "ERROR", "CANCEL")): break
dl = f"/tmp/kaggle_out_{a.slug}"; shutil.rmtree(dl, ignore_errors=True); os.makedirs(dl); kaggle("kernels", "output", ref, "-p", dl, check=False)
os.makedirs(a.out, exist_ok=True)
for r, _, fs in os.walk(dl):
    for f in fs:
        if f.endswith(".wav") or f.endswith(".log"): shutil.copy(os.path.join(r, f), os.path.join(a.out, f))
print(sorted(os.listdir(a.out)))
