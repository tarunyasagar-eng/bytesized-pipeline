"""Keep every character's head (and hat) inside the frame (owner 2026-12-29: 'many frames do not fit in the frame properly').
The renderer always zooms in a little and the camera moves zoom further, and "~close" crops zoomed on a fixed spot, so
hats and heads near the edge of a picture were cut off. This module finds the stickman heads in a picture once
(cached next to it) and gives the box that must stay visible: every head plus room for a hat above it.
  keep_box(path)                     -> (x0, y0, x1, y1) in source pixels, or None when no character is found
  fit_box(box, keep, W, H)           -> the camera box, widened and shifted just enough to contain `keep`
  edge_cut(path)                     -> True when a head + hat already touches the picture's edge (regenerate it)
usage: python pipeline/framing.py <project> [--scene-dir scenes_qwen]   (checks every shot of edit.json, start and end)"""
import json, os
import cv2
import numpy as np

HAT = 1.3      # room above a head for a hat, in head heights (a top hat with its brim is about 1.2 heads tall)
SIDE = 0.25    # room either side of a head, in head widths
BELOW = 0.2    # a little chin room
_MIN_R = 0.022  # ignore tiny background heads (radius < 2.2% of the picture height)
_C = {}
_V = os.path.getmtime(__file__)   # re-detect when these rules change

def _cache_path(path): return os.path.join(os.path.dirname(path), ".framing.json")

def head_boxes(path):
    """Head + hat boxes (source pixels) of the characters in a picture. Cached per scene dir, refreshed when the picture changes."""
    cp = _cache_path(path); name = os.path.basename(path); mt = os.path.getmtime(path)
    if cp not in _C: _C[cp] = json.load(open(cp)) if os.path.exists(cp) else {}
    e = _C[cp].get(name)
    if e and e["mtime"] == mt and e.get("v") == _V: return [tuple(b) for b in e["boxes"]]
    from qc_frames import heads
    img = cv2.imread(path); H, W = img.shape[:2]; boxes = []
    for h in heads(img, max_frac=0.35, min_fill=0.6):      # big close-up heads and heads partly behind a hand count here
        if h["r"] < _MIN_R * H or h["w"] > 0.7 * W: continue   # tiny extras, or a pale sky seen as one huge head
        boxes.append((h["x"] - SIDE * h["w"], h["y"] - HAT * h["h"], h["x"] + h["w"] * (1 + SIDE), h["y"] + h["h"] * (1 + BELOW)))
    # Byte: his orange cap sits on his head and breaks its round outline, so find the cap and keep the head under it
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    org = ((hsv[..., 0] > 8) & (hsv[..., 0] < 22) & (hsv[..., 1] > 150) & (hsv[..., 2] > 170)).astype("uint8")
    org = cv2.morphologyEx(org, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(org)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a > 0.002 * H * W and w > 1.3 * h:
            boxes.append((x - 0.1 * w, y - 0.15 * h, x + 1.1 * w, y + h + 0.85 * w))
    _C[cp][name] = dict(mtime=mt, v=_V, boxes=[list(map(float, b)) for b in boxes])
    json.dump(_C[cp], open(cp, "w"))
    return boxes

def source_keep(src, name):
    """What must stay whole in the source picture when it is shown as `name` (itself or one of its "~close" crops): all head + hat
    boxes, clipped to the picture. A project can set the area by hand in <scene_dir>/../keep.json, which replaces the detection:
    {"p1_a.png": [x0, y0, x1, y1], "s4_a~close.png": [...]}, always as fractions of the SOURCE picture."""
    W, H = _size(src); f = os.path.join(os.path.dirname(src), "..", "keep.json")
    k = json.load(open(f)).get(name) if os.path.exists(f) else None
    if k: return (k[0] * W, k[1] * H, k[2] * W, k[3] * H)
    bs = head_boxes(src)
    if not bs: return None
    return (max(0, min(b[0] for b in bs)), max(0, min(b[1] for b in bs)), min(W, max(b[2] for b in bs)), min(H, max(b[3] for b in bs)))

def keep_box(path):
    """What the camera must keep whole in this picture, in its own pixels. For a crop: the source's area, seen through the crop."""
    d, name = os.path.split(path)
    if "~" not in name: return source_keep(path, name)
    from zoomcrop import crop_box
    src = os.path.join(d, name.split("~", 1)[0] + ".png")
    if not os.path.exists(src): return source_keep(path, name)
    k = source_keep(src, name)
    if k is None: return None
    x0, y0, x1, y1 = crop_box(src, name); W, H = _size(path); sx, sy = W / (x1 - x0), H / (y1 - y0)
    return (max(0, (k[0] - x0) * sx), max(0, (k[1] - y0) * sy), min(W, (k[2] - x0) * sx), min(H, (k[3] - y0) * sy))

def edge_cut(path, gap=0.3):
    """A head already touches the picture's edge, or sits so close to the top that a hat is cut: the model framed it
    too tight, so regenerate it (the camera can't zoom out past the picture). Judged on the head itself, not the hat room."""
    W, H = _size(path); out = []
    for x0, y0, x1, y1 in head_boxes(path):
        w = (x1 - x0) / (1 + 2 * SIDE); h = (y1 - y0) / (1 + HAT + BELOW)
        hx0, hy0 = x0 + SIDE * w, y0 + HAT * h
        if hy0 < gap * h or hx0 < 0.05 * w or hx0 + w > W - 0.05 * w: out.append((round(hx0), round(hy0)))
    return out

def fit_box(box, keep, W, H):
    """Widen (keeping the aspect) and shift a camera box until `keep` is inside it, never past the picture."""
    if keep is None: return box
    x0, y0, x1, y1 = box; cw, ch = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    kw, kh = keep[2] - keep[0], keep[3] - keep[1]
    s = max(1.0, kw / cw, kh / ch); s = min(s, W / cw, H / ch)       # zoom out only as much as needed
    cw, ch = cw * s, ch * s
    lo, hi = keep[2] - cw / 2, keep[0] + cw / 2                    # centre range that contains keep horizontally
    cx = min(max(cx, lo), hi) if lo <= hi else (keep[0] + keep[2]) / 2
    lo, hi = keep[3] - ch / 2, keep[1] + ch / 2
    cy = min(max(cy, lo), hi) if lo <= hi else (keep[1] + keep[3]) / 2
    cx = min(max(cx, cw / 2), W - cw / 2); cy = min(max(cy, ch / 2), H - ch / 2)
    return (max(0.0, cx - cw / 2), max(0.0, cy - ch / 2), min(float(W), cx + cw / 2), min(float(H), cy + ch / 2))

def inside(keep, box, tol=1.0):
    return keep is None or (keep[0] >= box[0] - tol and keep[1] >= box[1] - tol and keep[2] <= box[2] + tol and keep[3] <= box[3] + tol)

_S = {}
def _size(path):
    if path not in _S:
        from PIL import Image
        with Image.open(path) as im: _S[path] = im.size
    return _S[path]

if __name__ == "__main__":
    import argparse, sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(); ap.add_argument("project"); ap.add_argument("--scene-dir")
    a = ap.parse_args()
    E = json.load(open(os.path.join(a.project, "edit.json")))
    sd = os.path.normpath(os.path.join(a.project, a.scene_dir or E.get("scene_dir", "scenes_qwen")))
    seen, cut, tight = set(), [], []
    for s in E["shots"]:
        im = s.get("img", "").split("@", 1)[0]
        if not im or im in seen or im.endswith(".mp4") or im.startswith(("d", "b_")): continue
        seen.add(im); p = os.path.join(sd, im)
        if os.path.exists(p) and "~" not in im and edge_cut(p): tight.append(im)
    print(f"{len(seen)} pictures; {len(tight)} generated with a head at the picture edge (regenerate):", " ".join(tight) or "none")
