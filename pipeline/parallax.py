"""2.5D parallax camera moves from a still frame + depth map (or from separate layers for Byte composites).
Near pixels move more than far ones, so the camera seems to glide through the scene.
Edges: the depth is dilated so foreground objects move as solid shapes; moves stay small (<= 3% of width) to avoid tearing.
usage (test): python pipeline/parallax.py out.mp4 --frames projects/x/scenes_qwen/a.png ... [--layers bg.png:byte_pose:x]"""
import argparse, os, subprocess
import numpy as np, cv2
from PIL import Image
W, H, FPS = 1280, 720, 30
def ease(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)
def load(p):
    im = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB)
    return cv2.resize(im, (int(W * 1.12), int(H * 1.12)), interpolation=cv2.INTER_LANCZOS4)
def depth_for(p, shape):
    dp = os.path.join(os.path.dirname(p), "depth", os.path.splitext(os.path.basename(p))[0] + ".png")
    d = cv2.imread(dp, cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535
    d = cv2.resize(d, (shape[1], shape[0]))
    d = cv2.dilate(d, np.ones((9, 9), np.uint8)); d = cv2.GaussianBlur(d, (0, 0), 3)
    return d
MOVES = {"slide_r": (1.0, 0.0, 0.035), "slide_l": (-1.0, 0.0, 0.035), "push": (0.0, 0.0, 0.0), "rise": (0.0, -1.0, 0.025)}
def parallax_frames(img, d, secs, move="slide_r", flat=False):
    h, w = img.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy, amp = MOVES[move]; cx, cy = w / 2, h / 2
    n = int(secs * FPS)
    for k in range(n):
        t = ease(k / max(1, n - 1)) - 0.5
        z = 1.0 + 0.06 * (t + 0.5) if move == "push" else 1.02
        if flat:
            sx = -dx * amp * w * t * 0.6; sy = -dy * amp * h * t * 0.6
            mx = cx + (xx - cx) / z + sx; my = cy + (yy - cy) / z + sy
        else:
            near = d - d.mean()                                        # near > 0 moves with the camera less (feels closer)
            zz = 1 + (z - 1) * (0.4 + 1.2 * d) if move == "push" else z
            mx = cx + (xx - cx) / zz - dx * amp * w * t * (0.15 + 1.1 * d)
            my = cy + (yy - cy) / zz - dy * amp * h * t * (0.15 + 1.1 * d)
        out = cv2.remap(img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        y0, x0 = (h - H) // 2, (w - W) // 2
        yield out[y0:y0 + H, x0:x0 + W]
def layer_frames(bg, fg_rgba, fx, secs, move="slide_r"):
    """Byte composite: background drifts slowly, Byte (foreground layer) moves faster -> clean parallax, no depth model"""
    h, w = bg.shape[:2]; n = int(secs * FPS); dx = MOVES[move][0]
    fh = int(H * 0.62); fw = int(fg_rgba.width * fh / fg_rgba.height); fg = np.asarray(fg_rgba.resize((fw, fh), Image.LANCZOS)).astype(np.float32)
    for k in range(n):
        t = ease(k / max(1, n - 1)) - 0.5
        bx = int((w - W) / 2 + dx * 0.012 * w * t); frame = bg[(h - H) // 2:(h - H) // 2 + H, bx:bx + W].astype(np.float32).copy()
        x0 = int(W * fx - fw / 2 - dx * 0.05 * W * t); y0 = int(H * 0.95 - fh)
        xa, xb = max(0, x0), min(W, x0 + fw); a = fg[:, xa - x0:xb - x0, 3:4] / 255
        frame[y0:y0 + fh, xa:xb] = frame[y0:y0 + fh, xa:xb] * (1 - a) + fg[:, xa - x0:xb - x0, :3] * a
        yield frame.astype(np.uint8)
def label(fr, txt):
    fr = fr.copy(); cv2.rectangle(fr, (20, 20), (20 + 26 * len(txt), 80), (230, 57, 70), -1)
    cv2.putText(fr, txt, (34, 64), cv2.FONT_HERSHEY_DUPLEX, 1.2, (255, 255, 255), 2, cv2.LINE_AA); return fr
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--frames", nargs="*", default=[]); ap.add_argument("--layers", nargs="*", default=[])
    a = ap.parse_args()
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
    moves = ["slide_r", "push", "slide_l", "rise"]
    for i, p in enumerate(a.frames):
        img = load(p); d = depth_for(p, img.shape); mv = moves[i % len(moves)]
        for fr in parallax_frames(img, d, 3.5, mv, flat=True): ff.stdin.write(label(fr, "NOW: FLAT").tobytes())
        for fr in parallax_frames(img, d, 3.5, mv): ff.stdin.write(label(fr, "NEW: PARALLAX").tobytes())
    for spec in a.layers:
        bgp, pose, fx = spec.split(":"); bg = load(bgp); fg = Image.open(os.path.join("cast/library/byte", pose + ".png")).convert("RGBA")
        img_flat = None
        for fr in layer_frames(bg, fg, float(fx), 3.5): ff.stdin.write(label(fr, "NEW: LAYER PARALLAX").tobytes())
    ff.stdin.close(); ff.wait(); print("wrote", a.out)
