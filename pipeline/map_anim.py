"""Animated real-geography maps (Natural Earth, public domain): a 3D-looking globe that turns and zooms to a place,
an animated route line that draws itself, a moving marker, highlighted regions and pop-in labels.
Spec (json): {"duration": 9, "keys": [[t, lat, lon, zoom], ...], "route": [[lat, lon], ...], "route_t": [t0, t1],
              "labels": [[t, lat, lon, "TEXT"], ...], "highlight": ["Canada"], "marker": "ship"}
usage: python pipeline/map_anim.py spec.json out.mp4 [--size 1920x1080]"""
import argparse, json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "assets", "fonts", "LilitaOne-Regular.ttf")
INK = (43, 32, 36); OCEAN_A = (31, 78, 121); OCEAN_B = (14, 44, 79); LAND = (236, 220, 178); LAND_HI = (250, 222, 120)
ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("out"); ap.add_argument("--size", default="1920x1080")
a = ap.parse_args(); W, H = map(int, a.size.split("x")); FPS = 30; SS = 2
S = json.load(open(a.spec))
def polys(path, names=None):
    out = []
    for f in json.load(open(os.path.join(ROOT, "assets", "geo", path)))["features"]:
        if names is not None and f["properties"].get("NAME") not in names: continue
        g = f["geometry"]; cs = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for p in cs: out.append(np.radians(np.array(p[0])[:, ::-1]))     # (lat, lon) radians, outer ring
    return out
_tp = os.path.join(ROOT, "assets", "geo", "terrain_8192.png")
TEX = np.asarray(Image.open(_tp if os.path.exists(_tp) else _tp.replace("8192", "4096")).convert("RGB")); TH_, TW_ = TEX.shape[:2]
LANDP = polys("ne_50m_land.geojson"); HIGH = polys("ne_50m_admin_0_countries.geojson", set(S.get("highlight", [])))
def ortho(latlon, lat0, lon0):
    lat, lon = latlon[..., 0], latlon[..., 1] - lon0
    cosc = np.sin(lat0) * np.sin(lat) + np.cos(lat0) * np.cos(lat) * np.cos(lon)
    x = np.cos(lat) * np.sin(lon); y = np.cos(lat0) * np.sin(lat) - np.sin(lat0) * np.cos(lat) * np.cos(lon)
    vis = cosc > 0
    r = np.hypot(x, y) + 1e-9; x = np.where(vis, x, x / r); y = np.where(vis, y, y / r)    # hidden points pinned to the horizon
    return x, y, vis
def cam(t):
    K = S["keys"]
    if t <= K[0][0]: return K[0][1:]
    for (t0, *a0), (t1, *a1) in zip(K, K[1:]):
        if t <= t1:
            u = (t - t0) / (t1 - t0); u = u * u * (3 - 2 * u)
            return [a0[0] + (a1[0] - a0[0]) * u, a0[1] + (a1[1] - a0[1]) * u, math.exp(math.log(a0[2]) + (math.log(a1[2]) - math.log(a0[2])) * u)]
    return K[-1][1:]
def font(sz): return ImageFont.truetype(FONT, int(sz))
STARS = np.random.default_rng(3).uniform(0, 1, (220, 3))
ROUTE = np.radians(np.array(S.get("route", []), float)) if S.get("route") else None
def dense(route, n=40):                          # great-circle-ish interpolation so the route curves on the globe
    pts = []
    for p, q in zip(route, route[1:]):
        for k in range(n): pts.append(p + (q - p) * k / n)
    pts.append(route[-1]); return np.array(pts)
RD = dense(ROUTE) if ROUTE is not None else None
def frame(t):
    lat0, lon0, zoom = cam(t); la, lo = math.radians(lat0), math.radians(lon0)
    w, h = W * SS, H * SS; R = 0.42 * h * zoom; cx, cy = w / 2, h / 2
    im = Image.new("RGB", (w, h), (12, 16, 34)); d = ImageDraw.Draw(im)
    for sx, sy, sb in STARS: d.ellipse([sx * w - 2, sy * h - 2, sx * w + 2, sy * h + 2], fill=(int(140 + 100 * sb),) * 3)
    glow = Image.new("L", (w, h), 0); ImageDraw.Draw(glow).ellipse([cx - R * 1.06, cy - R * 1.06, cx + R * 1.06, cy + R * 1.06], fill=150)
    im.paste((90, 170, 255), mask=glow.filter(ImageFilter.GaussianBlur(R * 0.05)))
    # globe surface: inverse orthographic projection, sampling the terrain texture (with light from the top-left)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); X = (xx - cx) / R; Y = (cy - yy) / R; rr = np.hypot(X, Y); inside = rr <= 1
    rho = np.clip(rr, 1e-6, 1); c = np.arcsin(rho)
    latp = np.arcsin(np.clip(np.cos(c) * np.sin(la) + Y * np.sin(c) * np.cos(la) / rho, -1, 1))
    lonp = lo + np.arctan2(X * np.sin(c), rho * np.cos(la) * np.cos(c) - Y * np.sin(la) * np.sin(c))
    ti = np.clip(((90 - np.degrees(latp)) / 180 * TH_).astype(np.int32), 0, TH_ - 1)
    tj = (((np.degrees(lonp) + 180) % 360) / 360 * TW_).astype(np.int32) % TW_
    surf = TEX[ti, tj].astype(np.float32)
    light = np.clip(0.55 + 0.45 * (np.sqrt(np.clip(1 - rr ** 2, 0, 1)) * 0.75 + (-X * 0.25 + Y * 0.25)), 0.35, 1.08)[..., None]
    arr = np.asarray(im).astype(np.float32); arr[inside] = (surf * light)[inside]; im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    def draw_polys(PS, fill, outline, width):
        for p in PS:
            x, y, v = ortho(p, la, lo)
            if not v.any(): continue
            pts = list(zip(cx + R * x, cy - R * y))
            if len(pts) > 2: d.polygon(pts, fill=fill, outline=outline, width=width)
    for p in LANDP:                                    # thin coastline
        x, y, v = ortho(p, la, lo)
        if v.sum() < 2: continue
        pts = [(cx + R * a_, cy - R * b_) for a_, b_, vv in zip(x, y, v) if vv]
        if len(pts) > 2: d.line(pts + [pts[0]], fill=(40, 52, 40), width=SS)
    if HIGH:
        k = min(1, max(0, (t - S.get("highlight_t", 0)) / 0.6))
        col = tuple(int(LAND[i] + (LAND_HI[i] - LAND[i]) * k) for i in range(3))
        draw_polys(HIGH, col, INK, 3 * SS)
    # terminator-style rim shading for a 3D feel
    edge = np.clip((rr - 0.9) / 0.1, 0, 1) * inside * 90
    im.paste((10, 20, 45), mask=Image.fromarray(edge.astype(np.uint8)))
    d = ImageDraw.Draw(im)
    # route drawing itself
    if RD is not None:
        t0, t1 = S.get("route_t", [0, S["duration"]]); u = min(1, max(0, (t - t0) / (t1 - t0)))
        n = max(2, int(len(RD) * u)); x, y, v = ortho(RD[:n], la, lo)
        pts = [(cx + R * a_, cy - R * b_) for a_, b_ in zip(x, y)]
        for k_ in range(0, len(pts) - 1, 2):
            if v[k_] and v[k_ + 1]: d.line([pts[k_], pts[k_ + 1]], fill=(230, 57, 70), width=7 * SS)
        if u > 0:
            mx, my = pts[-1]; px_, py_ = pts[max(0, len(pts) - 6)]
            facing = 1 if mx >= px_ else -1
            bob = math.sin(t * 5) * 3 * SS; tilt = math.sin(t * 3.3) * 4
            for k_ in range(1, 4):                                   # wake ripples behind the ship
                wx, wy = pts[max(0, len(pts) - 1 - k_ * 4)]
                d.arc([wx - 10 * SS * k_, wy - 4 * SS * k_ + 14 * SS, wx + 10 * SS * k_, wy + 4 * SS * k_ + 14 * SS], 20, 160, fill=(235, 245, 255), width=2 * SS)
            sh = Image.new("RGBA", (140 * SS, 140 * SS), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); o = 70 * SS; s_ = SS
            sd.polygon([(o - 46 * s_, o + 10 * s_), (o + 52 * s_, o + 10 * s_), (o + 36 * s_, o + 32 * s_), (o - 34 * s_, o + 32 * s_)], fill=(120, 72, 40), outline=INK, width=3 * s_)
            sd.line([(o, o + 10 * s_), (o, o - 48 * s_)], fill=INK, width=4 * s_)
            sd.polygon([(o + 4 * s_, o - 44 * s_), (o + 40 * s_, o + 2 * s_), (o + 4 * s_, o + 2 * s_)], fill=(250, 248, 240), outline=INK, width=3 * s_)
            sd.polygon([(o - 4 * s_, o - 36 * s_), (o - 32 * s_, o + 2 * s_), (o - 4 * s_, o + 2 * s_)], fill=(240, 236, 226), outline=INK, width=3 * s_)
            sd.polygon([(o, o - 48 * s_), (o + 18 * s_, o - 42 * s_), (o, o - 36 * s_)], fill=(230, 57, 70), outline=INK, width=2 * s_)
            if facing < 0: sh = sh.transpose(Image.FLIP_LEFT_RIGHT)
            sh = sh.rotate(tilt, resample=Image.BICUBIC)
            im.paste(sh, (int(mx - o), int(my - o - 18 * SS + bob)), sh); d = ImageDraw.Draw(im)
    LB = S.get("labels", []); shown = [l for l in LB if l[0] <= t][-S.get("max_labels", 2):]
    for lt, llat, llon, txt in shown:
        k = (t - lt) / 0.35
        if k < 0: continue
        sc = max(0.2, min(1.15, k)) if k < 1 else 1.0
        x, y, v = ortho(np.radians(np.array([[llat, llon]])), la, lo)
        if not v[0]: continue
        px, py = cx + R * x[0], cy - R * y[0]; f = font(46 * SS * sc); tw = d.textlength(txt, font=f)
        d.ellipse([px - 9 * SS, py - 9 * SS, px + 9 * SS, py + 9 * SS], fill=(255, 209, 102), outline=INK, width=3 * SS)
        bx, by = px + 22 * SS, py - 40 * SS
        d.rounded_rectangle([bx, by, bx + tw + 36 * SS, by + 66 * SS * sc], radius=30 * SS, fill=(230, 57, 70), outline=INK, width=4 * SS)
        d.text((bx + 18 * SS, by + 6 * SS), txt, font=f, fill="white")
    if S.get("title"):
        f = font(80 * SS); d.text((70 * SS, 60 * SS), S["title"], font=f, fill="white", stroke_width=8 * SS, stroke_fill=INK)
    return im.resize((W, H), Image.LANCZOS)
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
for k in range(int(S["duration"] * FPS)): ff.stdin.write(np.asarray(frame(k / FPS)).tobytes())
ff.stdin.close(); ff.wait(); print("wrote", a.out)
