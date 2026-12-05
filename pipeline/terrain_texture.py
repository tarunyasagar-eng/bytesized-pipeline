"""Build a natural-looking terrain texture (equirectangular, 4096x2048) from Natural Earth data (public domain):
green lowlands by climate band, tan deserts, brown mountains/plateaus, white ice, coastal shallows, soft noise.
Writes assets/geo/terrain_4096.png once; map_anim.py samples it."""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = os.path.join(ROOT, "assets", "geo")
import sys
TW, TH = (8192, 4096) if '--hi' in sys.argv else (4096, 2048)
def xy(c): return [((lon + 180) / 360 * TW, (90 - lat) / 180 * TH) for lon, lat in c]
def mask(path, keep=lambda p: True):
    m = Image.new("L", (TW, TH), 0); d = ImageDraw.Draw(m)
    for f in json.load(open(os.path.join(G, path)))["features"]:
        if not keep(f["properties"]): continue
        g = f["geometry"]; cs = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for p in cs:
            d.polygon(xy(p[0]), fill=255)
            for hole in p[1:]: d.polygon(xy(hole), fill=0)
    return np.asarray(m, np.float32) / 255
land = mask("ne_50m_land.geojson")
desert = mask("ne_50m_geography_regions_polys.geojson", lambda p: p.get("FEATURECLA") == "Desert")
mount = mask("ne_50m_geography_regions_polys.geojson", lambda p: p.get("FEATURECLA") in ("Range/mtn", "Plateau"))
ice = mask("ne_50m_glaciated_areas.geojson")
rng = np.random.default_rng(5)
def noise(scale, octaves=6):
    out = np.zeros((TH, TW), np.float32); amp = 1.0
    for o in range(octaves):
        s = max(2, int(scale * 2 ** o)); n = rng.uniform(-1, 1, (s // 2 + 1, s + 1)).astype(np.float32)
        out += amp * np.asarray(Image.fromarray(n).resize((TW, TH), Image.BICUBIC)); amp *= 0.5
    return out / 1.9
n1, n2, n3 = noise(24), noise(60, 4), noise(400, 3)       # n3: fine grain for close-ups
lat = np.linspace(90, -90, TH)[:, None] * np.ones((1, TW)); al = np.abs(lat) + 7 * noise(10, 3)   # wobbly climate edges
def band(lo, hi, w=10): return np.clip((al - lo) / w + 0.5, 0, 1) * np.clip((hi - al) / w + 0.5, 0, 1)
C = lambda *c: np.array(c, np.float32)
col = (band(0, 18) [..., None] * C(62, 128, 58) + band(18, 34)[..., None] * C(128, 146, 74) + band(34, 52)[..., None] * C(88, 136, 66)
       + band(52, 64)[..., None] * C(66, 108, 62) + band(64, 74)[..., None] * C(132, 128, 92) + band(74, 91)[..., None] * C(214, 220, 222))
col /= np.clip(band(0, 18) + band(18, 34) + band(34, 52) + band(52, 64) + band(64, 74) + band(74, 91), 1e-3, None)[..., None]
def soft(m, r): return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
d_ = soft(desert, 10) * (0.85 + 0.15 * n2); m_ = soft(mount, 6) * (0.7 + 0.3 * n1); i_ = np.maximum(soft(ice, 3), (al > 80) * land)
col = col * (1 - d_[..., None]) + C(214, 184, 126) * d_[..., None]
col = col * (1 - m_[..., None] * 0.8) + C(138, 108, 78) * (m_[..., None] * 0.8)
col = col * (1 - i_[..., None]) + C(238, 243, 247) * i_[..., None]
col *= (1 + 0.10 * n1 + 0.05 * n2 + 0.04 * n3)[..., None]
ridge = (1 - np.abs(noise(180, 5))) ** 3                       # ridged noise = mountain ridges
height = ridge * (0.07 + 1.5 * soft(mount, 14)) + 0.06 * n1
gy, gx = np.gradient(height); shade = np.clip(1 + 7 * (-gx * 0.7 - gy * 0.7) * (TW / 4096), 0.6, 1.35)
col *= shade[..., None] * land[..., None] + (1 - land[..., None])
# lakes and rivers
lakes = mask("ne_50m_lakes.geojson")
rv = Image.new("L", (TW, TH), 0); rd = ImageDraw.Draw(rv)
for f in json.load(open(os.path.join(G, "ne_50m_rivers_lake_centerlines.geojson")))["features"]:
    g = f["geometry"]; ls = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
    for l in ls:
        if len(l) > 1: rd.line(xy(l), fill=255, width=max(1, TW // 4096))
rivers = np.asarray(rv.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
water = np.clip(lakes + rivers * 0.85, 0, 1)[..., None] * (1 - i_[..., None])
col = col * (1 - water) + C(40, 96, 150) * water
# ocean: deep blue with lighter coastal shallows
shallow = soft(np.asarray(Image.fromarray((land * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)), np.float32) / 255, 8)
ocean = C(22, 70, 120) * (1 - shallow[..., None] * 0.6) + C(52, 128, 170) * (shallow[..., None] * 0.6)
ocean *= (1 + 0.04 * n2)[..., None]
lm = soft(land, 1.2)[..., None]
tex = np.clip(col * lm + ocean * (1 - lm), 0, 255).astype(np.uint8)
Image.fromarray(tex).save(os.path.join(G, f"terrain_{TW}.png")); print("terrain texture written")
