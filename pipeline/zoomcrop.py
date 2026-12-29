"""Local camera variants of a generated frame: "<base>~close.png", "~left", "~right", "~top".
They replace Qwen "same scene, camera closer/wider" edits, which drifted in colour and contrast and sometimes
dropped objects (owner 2026-12-14: 'the contrast suddenly jumps in the same scene'). A crop keeps the exact look.
usage: python pipeline/zoomcrop.py <scene_dir> <name~kind.png> ...   (build_edit_long.py calls make() itself)"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import framing

KINDS = {"close": (1.38, 0.5, 0.45), "left": (1.25, 0.3, 0.5), "right": (1.25, 0.7, 0.5), "top": (1.25, 0.5, 0.3)}

def crop_box(src, name):
    """The part of the source picture (pixels) that a "<base>~kind.png" crop shows."""
    z, fx, fy = KINDS[name[:-4].split("~", 1)[1]]; W, H = framing._size(src); w, h = round(W / z), round(H / z)
    x0 = min(max(round(fx * W - w / 2), 0), W - w); y0 = min(max(round(fy * H - h / 2), 0), H - h)
    # keep every head and hat of the frame inside the crop: widen/shift it as needed (owner 2026-12-29)
    return framing.fit_box((x0, y0, x0 + w, y0 + h), framing.source_keep(src, name), W, H)

def make(scene_dir, name):
    out = os.path.join(scene_dir, name)
    if "~" not in name: return out
    base, kind = name[:-4].split("~", 1)
    src = os.path.join(scene_dir, base + ".png")
    # re-cut when the frame was repaired after the crop was made (stale crops of replaced frames reached a render, microwave 2026-12-19)
    if os.path.exists(out) and os.path.getmtime(out) >= max(os.path.getmtime(src), os.path.getmtime(framing.__file__)): return out
    im = Image.open(src).convert("RGB"); W, H = im.size
    b = crop_box(src, name)
    im.crop(tuple(round(v) for v in b)).resize((W, H), Image.LANCZOS).save(out)
    return out

if __name__ == "__main__":
    for n in sys.argv[2:]: print(make(sys.argv[1], n))
