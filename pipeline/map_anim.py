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
    # ocean with a lit-from-top-left shading
    yy, xx = np.mgrid[0:h, 0:w]; rr = np.hypot(xx - cx, yy - cy) / R; inside = rr <= 1
    shade = np.clip(1 - 0.55 * np.hypot((xx - cx) / R + 0.35, (yy - cy) / R + 0.35) / 1.6, 0, 1)[..., None]
    ocean = (np.array(OCEAN_B) + (np.array(OCEAN_A) - np.array(OCEAN_B)) * shade).astype(np.uint8)
    arr = np.asarray(im).copy(); arr[inside] = ocean[inside]; im = Image.fromarray(arr); d = ImageDraw.Draw(im)
    # graticule
    for gl in range(-80, 90, 20):
        ll = np.radians(np.stack([np.full(181, gl), np.linspace(-180, 180, 181)], 1)); x, y, v = ortho(ll, la, lo)
        pts = [(cx + R * a_, cy - R * b_) for a_, b_, vv in zip(x, y, v) if vv]
        if len(pts) > 1: d.line(pts, fill=(60, 110, 160), width=SS)
    def draw_polys(PS, fill, outline, width):
        for p in PS:
            x, y, v = ortho(p, la, lo)
            if not v.any(): continue
            pts = list(zip(cx + R * x, cy - R * y))
            if len(pts) > 2: d.polygon(pts, fill=fill, outline=outline, width=width)
    draw_polys(LANDP, LAND, INK, 2 * SS)
    if HIGH:
        k = min(1, max(0, (t - S.get("highlight_t", 0)) / 0.6))
        col = tuple(int(LAND[i] + (LAND_HI[i] - LAND[i]) * k) for i in range(3))
        draw_polys(HIGH, col, INK, 3 * SS)
    # terminator-style rim shading for a 3D feel
    rim = Image.new("L", (w, h), 0); ImageDraw.Draw(rim).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
    edge = np.clip((rr - 0.82) / 0.18, 0, 1) * inside * 110 + np.clip(np.hypot((xx - cx) / R - 0.45, (yy - cy) / R - 0.45) - 0.9, 0, 1) * inside * 90
    dark = Image.fromarray(np.clip(edge, 0, 200).astype(np.uint8)); im.paste((5, 10, 25), mask=dark)
    d = ImageDraw.Draw(im)
    # route drawing itself
    if RD is not None:
        t0, t1 = S.get("route_t", [0, S["duration"]]); u = min(1, max(0, (t - t0) / (t1 - t0)))
        n = max(2, int(len(RD) * u)); x, y, v = ortho(RD[:n], la, lo)
        pts = [(cx + R * a_, cy - R * b_) for a_, b_ in zip(x, y)]
        for k_ in range(0, len(pts) - 1, 2):
            if v[k_] and v[k_ + 1]: d.line([pts[k_], pts[k_ + 1]], fill=(230, 57, 70), width=7 * SS)
        if u > 0:
            mx, my = pts[-1]; rM = 16 * SS
            d.ellipse([mx - rM * 1.7, my - rM * 1.7, mx + rM * 1.7, my + rM * 1.7], fill=(255, 255, 255))
            d.ellipse([mx - rM, my - rM, mx + rM, my + rM], fill=(230, 57, 70), outline=INK, width=3 * SS)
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
