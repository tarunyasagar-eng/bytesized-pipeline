"""Depth maps for 2.5D parallax, computed on a Kaggle CPU session (no GPU quota used; HuggingFace isn't reachable here).
Model: Depth Anything V2 Small (Apache-2.0; the Base/Large checkpoints are non-commercial, so never use them).
Writes <scene_dir>/depth/<name>.png (16-bit, bright = near).
usage: python pipeline/depth_maps.py projects/<name>/scenes_qwen img1.png img2.png ... [--slug bytesized-depth]"""
import argparse, base64, io, json, os, shutil, subprocess, sys, time, zipfile
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_scenes import kaggle, OWNER
ap = argparse.ArgumentParser(); ap.add_argument("scene_dir"); ap.add_argument("imgs", nargs="+"); ap.add_argument("--slug", default="bytesized-depth")
a = ap.parse_args()
payload = {}
for n in a.imgs:
    b = io.BytesIO(); Image.open(os.path.join(a.scene_dir, n)).convert("RGB").save(b, "JPEG", quality=92); payload[n] = base64.b64encode(b.getvalue()).decode()
SRC = r'''
import subprocess, sys, json, base64, io, os
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-U", "transformers"], check=False)
import numpy as np, torch
from PIL import Image
from transformers import pipeline
IMGS = json.loads(r"""__IMGS__""")
pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device=-1)
os.makedirs("/kaggle/working/depth", exist_ok=True)
for n, b64 in IMGS.items():
    im = Image.open(io.BytesIO(base64.b64decode(b64))).convert("RGB")
    d = pipe(im)["predicted_depth"].squeeze().float().numpy()
    d = (d - d.min()) / (d.max() - d.min() + 1e-6)
    d = np.asarray(Image.fromarray((d * 65535).astype(np.uint16)).resize(im.size, Image.BICUBIC))
    Image.fromarray(d.astype(np.uint16)).save("/kaggle/working/depth/" + os.path.splitext(n)[0] + ".png")
    print("depth", n, flush=True)
'''.replace("__IMGS__", json.dumps(payload))
work = f"/tmp/kaggle_push_{a.slug}"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
open(f"{work}/depth.py", "w").write(SRC)
json.dump({"id": f"{OWNER}/{a.slug}", "title": a.slug.replace("-", " ").title(), "code_file": "depth.py", "language": "python",
           "kernel_type": "script", "is_private": True, "enable_gpu": False, "enable_internet": True, "dataset_sources": []},
          open(f"{work}/kernel-metadata.json", "w"), indent=1)
out = kaggle("kernels", "push", "-p", work); print(out[-300:])
if "error" in out.lower(): sys.exit("push rejected")
ref = f"{OWNER}/{a.slug}"
for _ in range(120):
    time.sleep(30); st = kaggle("kernels", "status", ref, check=False); print(st.strip().splitlines()[-1], flush=True)
    if "COMPLETE" in st or "ERROR" in st or "CANCEL" in st: break
dl = f"/tmp/kaggle_out_{a.slug}"; shutil.rmtree(dl, ignore_errors=True); os.makedirs(dl)
kaggle("kernels", "output", ref, "-p", dl, check=False)
os.makedirs(os.path.join(a.scene_dir, "depth"), exist_ok=True); n = 0
for root, _, fs in os.walk(dl):
    for f in fs:
        if root.endswith("depth") and f.endswith(".png"): shutil.copy(os.path.join(root, f), os.path.join(a.scene_dir, "depth", f)); n += 1
print(n, "depth maps ->", os.path.join(a.scene_dir, "depth"))
