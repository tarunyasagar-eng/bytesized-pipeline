"""Composite Byte pose cut-outs (cast/library/byte/*.png) onto empty Qwen backgrounds: no GPU, Byte always clean.
spec (json list): {"id": "k093", "bg": "p093bg_0_a.png", "pose": "19_thinking_with_a_hand", "x": 0.7, "h": 0.62, "flip": false}
  x = horizontal centre (0-1), h = Byte's height as a fraction of frame height, feet at "floor" (default 0.93).
Adds a soft contact shadow and matches Byte's brightness/warmth to the background so he doesn't look pasted on.
usage: python pipeline/comp_shots.py projects/<name>/comps.json [--scene-dir scenes_qwen]"""
import argparse, json, os
import numpy as np
from PIL import Image, ImageFilter, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--scene-dir", default="scenes_qwen"); a = ap.parse_args()
SD = os.path.join(os.path.dirname(a.spec), a.scene_dir)
for c in json.load(open(a.spec)):
    bg = Image.open(os.path.join(SD, c["bg"])).convert("RGB").resize((1920, 1080), Image.LANCZOS)
    fg = Image.open(os.path.join(ROOT, "cast", "library", "byte", c["pose"] + ".png")).convert("RGBA")
    if c.get("flip"): fg = ImageOps.mirror(fg)
    al = fg.getchannel("A").filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.8))   # eat the white fringe
    fg.putalpha(al)
    h = int(1080 * c.get("h", 0.62)); w = int(fg.width * h / fg.height); fg = fg.resize((w, h), Image.LANCZOS)
    # light match: nudge Byte's colours toward the background's average tone (subtle, keeps his white head white-ish)
    bga = np.asarray(bg, dtype=np.float32).reshape(-1, 3).mean(0); arr = np.asarray(fg, dtype=np.float32)
    tint = (bga / bga.mean()) ** 0.25; lum = min(1.0, 0.8 + 0.2 * bga.mean() / 160)
    arr[..., :3] = np.clip(arr[..., :3] * tint * lum, 0, 255); fg = Image.fromarray(arr.astype(np.uint8), "RGBA")
    cx = int(1920 * c.get("x", 0.5)); fy = int(1080 * c.get("floor", 0.93)); x0, y0 = cx - w // 2, fy - h
    sh = Image.new("L", (1920, 1080), 0); sw = int(w * 0.9)
    from PIL import ImageDraw
    ImageDraw.Draw(sh).ellipse([cx - sw // 2, fy - h // 40 - 8, cx + sw // 2, fy + h // 40 + 8], fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    bg = Image.composite(Image.new("RGB", bg.size, (30, 20, 15)), bg, sh)
    bg.paste(fg, (x0, y0), fg)
    out = os.path.join(SD, c["id"] + ".png"); bg.save(out); print("comp", out)
