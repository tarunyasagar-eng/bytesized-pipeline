"""Rich illustrated card kit (v2): textured scene backgrounds, lighting, glossy objects, 3D titles.
Cards are SVG in HTML, rendered by pipeline/render_cards.py. Byte poses come from cast/library/byte."""
import math, os, random
INK, RED, GOLD, CREAM = "#24181c", "#d1495b", "#e9b44c", "#fdf3dc"
BYTE_DIR = "../../../cast/library/byte_card"   # fringe-cleaned copies, made by clean_byte()
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def clean_byte(pose):
    """Eat the white cutout fringe (same as comp_shots) and cache the result."""
    from PIL import Image, ImageFilter
    src = os.path.join(ROOT, "cast/library/byte", pose + ".png"); dst = os.path.join(ROOT, "cast/library/byte_card", pose + ".png")
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        im = Image.open(src).convert("RGBA")
        im.putalpha(im.getchannel("A").filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.8))); im.save(dst)

DEFS = f'''<defs>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="3"/>
 <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.09 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="woodf"><feTurbulence type="fractalNoise" baseFrequency="0.004 0.09" numOctaves="3" seed="7"/>
 <feColorMatrix values="0 0 0 0 0.25  0 0 0 0 0.12  0 0 0 0 0.04  0 0 0 0.55 0"/></filter>
<filter id="velvetf"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.004" numOctaves="3" seed="2"/>
 <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0.05  0 0 0 0.45 0"/></filter>
<filter id="icef"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="4" seed="9"/>
 <feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.35 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity="0.45"/></filter>
<filter id="shs" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="#000" flood-opacity="0.4"/></filter>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
<radialGradient id="vig" cx="0.5" cy="0.45" r="0.78"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>
<radialGradient id="spot" cx="0.5" cy="0.0" r="0.9"><stop offset="0" stop-color="#fff6d8" stop-opacity="0.55"/><stop offset="0.6" stop-color="#fff6d8" stop-opacity="0.08"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff1b8"/><stop offset="0.35" stop-color="#f2c14e"/><stop offset="0.7" stop-color="#c98a1c"/><stop offset="1" stop-color="#8a5a10"/></linearGradient>
<linearGradient id="goldside" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5a10"/><stop offset="0.5" stop-color="#d9a032"/><stop offset="1" stop-color="#7a4c0c"/></linearGradient>
<linearGradient id="tin" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6f767e"/><stop offset="0.18" stop-color="#e9edf1"/><stop offset="0.3" stop-color="#ffffff"/><stop offset="0.55" stop-color="#aeb5bd"/><stop offset="0.85" stop-color="#7d858e"/><stop offset="1" stop-color="#5a6169"/></linearGradient>
<linearGradient id="tintop" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#9aa2ab"/></linearGradient>
<linearGradient id="label" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c9b48a"/><stop offset="0.25" stop-color="#fbf0d4"/><stop offset="0.6" stop-color="#e8d6ad"/><stop offset="1" stop-color="#a89268"/></linearGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.4" stop-color="#c3cad2"/><stop offset="1" stop-color="#5d656e"/></linearGradient>
<linearGradient id="woodh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6b3a1a"/><stop offset="0.35" stop-color="#b86b34"/><stop offset="0.6" stop-color="#9a5427"/><stop offset="1" stop-color="#5a2e12"/></linearGradient>
<linearGradient id="leather" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c98b52"/><stop offset="0.5" stop-color="#9a5e2e"/><stop offset="1" stop-color="#5e3315"/></linearGradient>
<linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="red3d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a85"/><stop offset="1" stop-color="#b8283c"/></linearGradient>
<linearGradient id="blue3d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fb0ee"/><stop offset="1" stop-color="#245d9c"/></linearGradient>
<linearGradient id="titleg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#ffe7a3"/></linearGradient>
<marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#fff"/></marker>
</defs>'''


def page(path, title, bg, body, title_fill="url(#titleg)"):
    t = title3d(110, 150, title, 92, title_fill)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1920" height="1080" viewBox="0 0 1920 1080">{DEFS}'
           f'{bg}{body}<rect width="1920" height="1080" fill="url(#vig)"/>{t}'
           f'<rect width="1920" height="1080" fill="#fff" filter="url(#grain)"/></svg>')
    open(path, "w").write('<!doctype html><html><head><meta charset="utf-8">'
                          '<link rel="stylesheet" href="../../../assets/cards/card.css"></head><body>' + svg + '</body></html>')


def title3d(x, y, txt, size, fill):
    s = "".join(f'<text x="{x + d*0.6:.1f}" y="{y + d:.1f}" font-size="{size}" fill="#2a1410">{txt}</text>' for d in range(10, 0, -1))
    return (f'<g filter="url(#shs)">{s}<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" stroke="#2a1410" stroke-width="7" paint-order="stroke">{txt}</text></g>')


def plaque(cx, cy, txt, size=56, fill="url(#red3d)", col="#fff"):
    w, h = size * 0.58 * len(txt) + 90, size * 1.6
    x, y = cx - w / 2, cy - h / 2
    return (f'<g filter="url(#sh)"><rect x="{x:.0f}" y="{y + 8:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="#2a1410"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="{fill}" stroke="#2a1410" stroke-width="5"/>'
            f'<rect x="{x + 14:.0f}" y="{y + 6:.0f}" width="{w - 28:.0f}" height="{h*0.42:.0f}" rx="{h*0.21:.0f}" fill="url(#gloss)"/>'
            f'<text x="{cx}" y="{cy + size*0.34:.0f}" font-size="{size}" fill="{col}" text-anchor="middle" stroke="#2a1410" stroke-width="4" paint-order="stroke">{txt}</text></g>')


def gold_plaque(cx, cy, txt, size=60):
    w, h = size * 0.6 * len(txt) + 120, size * 1.75
    x, y = cx - w / 2, cy - h / 2
    return (f'<g filter="url(#sh)"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="18" fill="url(#gold)" stroke="#5a3a08" stroke-width="6"/>'
            f'<rect x="{x + 12:.0f}" y="{y + 12:.0f}" width="{w - 24:.0f}" height="{h - 24:.0f}" rx="10" fill="none" stroke="#8a5a10" stroke-width="3"/>'
            + "".join(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="6" fill="#8a5a10"/>' for px in (x + 26, x + w - 26) for py in (y + 26, y + h - 26))
            + f'<text x="{cx}" y="{cy + size*0.36 + 3:.0f}" font-size="{size}" fill="#fff3c4" fill-opacity="0.7" text-anchor="middle">{txt}</text>'
            f'<text x="{cx}" y="{cy + size*0.36:.0f}" font-size="{size}" fill="#3a1e02" text-anchor="middle">{txt}</text></g>')


# ---------- backgrounds ----------
def bg_velvet(col1="#3a1830", col2="#140812"):
    return (f'<radialGradient id="vel" cx="0.5" cy="0.35" r="0.8"><stop offset="0" stop-color="{col1}"/><stop offset="1" stop-color="{col2}"/></radialGradient>'
            f'<rect width="1920" height="1080" fill="url(#vel)"/><rect width="1920" height="1080" filter="url(#velvetf)"/>'
            + "".join(f'<path d="M{x} 0 Q{x + 40} 540 {x - 10} 1080" stroke="#000" stroke-opacity="0.18" stroke-width="40" fill="none"/>' for x in range(60, 1920, 170))
            + '<rect width="1920" height="1080" fill="url(#spot)"/>')


def bg_wood_wall(top="#7a4a26", bot="#4a2a14"):
    s = f'<linearGradient id="ww" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient><rect width="1920" height="1080" fill="url(#ww)"/>'
    s += '<rect width="1920" height="1080" filter="url(#woodf)"/>'
    s += "".join(f'<path d="M0 {y} L1920 {y}" stroke="#2a1608" stroke-opacity="0.55" stroke-width="5"/>' for y in range(120, 1080, 150))
    return s + '<rect width="1920" height="1080" fill="url(#spot)"/>'


def table(y=820, col="#8a5228"):
    return (f'<linearGradient id="tb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="#3a1e0a"/></linearGradient>'
            f'<rect x="0" y="{y}" width="1920" height="{1080 - y}" fill="url(#tb)"/><rect x="0" y="{y}" width="1920" height="{1080 - y}" filter="url(#woodf)"/>'
            f'<rect x="0" y="{y}" width="1920" height="6" fill="#f2c28a" fill-opacity="0.5"/>')


def bg_ice():
    return ('<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d2238"/><stop offset="0.6" stop-color="#2d5878"/><stop offset="1" stop-color="#9cc7dc"/></linearGradient>'
            '<rect width="1920" height="1080" fill="url(#sky)"/><rect width="1920" height="1080" filter="url(#icef)" opacity="0.5"/>'
            + "".join(f'<circle cx="{random.Random(i).random()*1920:.0f}" cy="{random.Random(i+99).random()*500:.0f}" r="{1 + random.Random(i+7).random()*2:.1f}" fill="#fff" opacity="0.7"/>' for i in range(90)))


def bg_lab():
    return ('<linearGradient id="lab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16303a"/><stop offset="1" stop-color="#0a161c"/></linearGradient>'
            '<rect width="1920" height="1080" fill="url(#lab)"/>'
            + "".join(f'<path d="M{x} 0 L{x} 1080" stroke="#3fa0b0" stroke-opacity="0.07" stroke-width="2"/>' for x in range(0, 1920, 60))
            + "".join(f'<path d="M0 {y} L1920 {y}" stroke="#3fa0b0" stroke-opacity="0.07" stroke-width="2"/>' for y in range(0, 1080, 60))
            + '<rect width="1920" height="1080" fill="url(#spot)" opacity="0.6"/>')


# ---------- objects ----------
def coin_flat(cx, cy, r, tilt=0.38, rot=0):
    ry = r * tilt; th = r * 0.14
    return (f'<g transform="rotate({rot} {cx} {cy})"><ellipse cx="{cx}" cy="{cy + th:.0f}" rx="{r}" ry="{ry:.0f}" fill="url(#goldside)" stroke="#4a2c06" stroke-width="3"/>'
            f'<rect x="{cx - r}" y="{cy:.0f}" width="{2*r}" height="{th:.0f}" fill="url(#goldside)"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{ry:.0f}" fill="url(#gold)" stroke="#4a2c06" stroke-width="3"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.72:.0f}" ry="{ry*0.72:.0f}" fill="none" stroke="#8a5a10" stroke-width="3"/>'
            f'<path d="M{cx - r*0.5:.0f} {cy - ry*0.35:.0f} Q{cx} {cy - ry*0.9:.0f} {cx + r*0.5:.0f} {cy - ry*0.35:.0f}" stroke="#fff" stroke-opacity="0.6" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


def coin_up(cx, cy, r):
    return (f'<g filter="url(#shs)"><circle cx="{cx + r*0.1:.0f}" cy="{cy}" r="{r}" fill="#7a4c0c"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#gold)" stroke="#4a2c06" stroke-width="4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.74:.0f}" fill="none" stroke="#8a5a10" stroke-width="4"/>'
            f'<text x="{cx}" y="{cy + r*0.3:.0f}" font-size="{r*0.85:.0f}" fill="#8a5a10" text-anchor="middle">F</text>'
            f'<path d="M{cx - r*0.6:.0f} {cy - r*0.45:.0f} A{r*0.8:.0f} {r*0.8:.0f} 0 0 1 {cx + r*0.2:.0f} {cy - r*0.78:.0f}" stroke="#fff" stroke-opacity="0.7" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def sparkle(cx, cy, s=1.0, col="#fff6c8"):
    return (f'<path d="M{cx} {cy - 30*s} Q{cx + 4*s} {cy - 4*s} {cx + 30*s} {cy} Q{cx + 4*s} {cy + 4*s} {cx} {cy + 30*s} Q{cx - 4*s} {cy + 4*s} {cx - 30*s} {cy} Q{cx - 4*s} {cy - 4*s} {cx} {cy - 30*s} Z" fill="{col}"/>')


def can3d(cx, cy, s=1.0, rusty=False):
    w, h = 170 * s, 220 * s; x, y = cx - w / 2, cy - h / 2; ry = 22 * s
    g = f'<g filter="url(#sh)"><ellipse cx="{cx}" cy="{y + h:.0f}" rx="{w/2:.0f}" ry="{ry:.0f}" fill="#5a6169" stroke="{INK}" stroke-width="4"/>'
    g += f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="url(#tin)"/>'
    for f in (0.08, 0.16, 0.84, 0.92):
        g += f'<path d="M{x:.0f} {y + h*f:.0f} Q{cx} {y + h*f + ry*0.9:.0f} {x + w:.0f} {y + h*f:.0f}" stroke="#4a525a" stroke-opacity="0.55" stroke-width="3" fill="none"/>'
    g += (f'<path d="M{x:.0f} {y + h*0.24:.0f} Q{cx} {y + h*0.24 + ry:.0f} {x + w:.0f} {y + h*0.24:.0f} L{x + w:.0f} {y + h*0.76:.0f} Q{cx} {y + h*0.76 + ry:.0f} {x:.0f} {y + h*0.76:.0f} Z" fill="url(#label)" stroke="#6b5a3a" stroke-width="3"/>')
    g += f'<path d="M{x:.0f} {y:.0f} L{x:.0f} {y + h:.0f} M{x + w:.0f} {y:.0f} L{x + w:.0f} {y + h:.0f}" stroke="{INK}" stroke-width="4"/>'
    g += f'<rect x="{x + w*0.2:.0f}" y="{y + 6:.0f}" width="{w*0.07:.0f}" height="{h - 12:.0f}" fill="#fff" opacity="0.45"/>'
    g += f'<ellipse cx="{cx}" cy="{y:.0f}" rx="{w/2:.0f}" ry="{ry:.0f}" fill="url(#tintop)" stroke="{INK}" stroke-width="4"/>'
    g += f'<ellipse cx="{cx}" cy="{y:.0f}" rx="{w*0.42:.0f}" ry="{ry*0.8:.0f}" fill="none" stroke="#7d858e" stroke-width="3"/>'
    g += f'<ellipse cx="{cx}" cy="{y:.0f}" rx="{w*0.3:.0f}" ry="{ry*0.55:.0f}" fill="none" stroke="#9aa2ab" stroke-width="2"/>'
    return g + '</g>'


def claw3d(x, y, s=1.0, rot=0):
    return (f'<g transform="rotate({rot} {x} {y}) scale({s}) translate({x/s - x:.1f} {y/s - y:.1f})" filter="url(#sh)">'
            f'<rect x="{x - 26}" y="{y}" width="52" height="260" rx="22" fill="url(#woodh)" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M{x - 12 + k*8} {y + 20} Q{x - 6 + k*8} {y + 130} {x - 12 + k*8} {y + 240}" stroke="#4a2410" stroke-opacity="0.4" stroke-width="2" fill="none"/>' for k in range(4))
            + f'<rect x="{x - 32}" y="{y - 18}" width="64" height="26" rx="6" fill="url(#steel)" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x - 14} {y - 18} L{x - 14} {y - 120} Q{x - 10} {y - 175} {x + 50} {y - 168} Q{x + 92} {y - 160} {x + 84} {y - 112} L{x + 58} {y - 120} Q{x + 60} {y - 140} {x + 34} {y - 140} Q{x + 14} {y - 138} {x + 14} {y - 110} L{x + 14} {y - 18} Z" fill="url(#steel)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x - 4} {y - 30} L{x - 4} {y - 115}" stroke="#fff" stroke-opacity="0.8" stroke-width="5" stroke-linecap="round"/></g>')


def byte(pose, x, y, h, flip=False):
    """Byte cutout; (x, y) = bottom centre. Library PNGs are ~1:1.3 (w:h)."""
    w = h * 0.6; clean_byte(pose)
    tr = f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ""
    return (f'<ellipse cx="{x}" cy="{y - 6}" rx="{w*0.32:.0f}" ry="16" fill="#000" opacity="0.35" filter="url(#soft)"/>'
            f'<g{tr}><image href="{BYTE_DIR}/{pose}.png" x="{x - w/2:.0f}" y="{y - h:.0f}" width="{w:.0f}" height="{h:.0f}" preserveAspectRatio="xMidYMax meet"/></g>')
