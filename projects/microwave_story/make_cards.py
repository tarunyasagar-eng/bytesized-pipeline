"""Microwave video diagram cards (D: shots). Writes cards/<id>.html; render with pipeline/render_cards.py projects/microwave_story.
Look: dark teal "lab" background with a grid, glossy objects, white-and-gold labels. Keep the bottom ~200 px calm for captions.
Any stickman drawn here follows the channel rule: plain round white head, dot eyes, small mouth."""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from cardkit import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards"); os.makedirs(D, exist_ok=True)
def out(cid): return os.path.join(D, cid + ".html")
K = "#1b1420"
EX = '''<defs>
<linearGradient id="mwbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c9d0d8"/></linearGradient>
<radialGradient id="mwglow" cx="0.5" cy="0.5" r="0.6"><stop offset="0" stop-color="#ffe9a8"/><stop offset="1" stop-color="#e0902a"/></radialGradient>
<linearGradient id="copper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffc49a"/><stop offset="0.5" stop-color="#c8703a"/><stop offset="1" stop-color="#7a3a14"/></linearGradient>
<linearGradient id="choc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5030"/><stop offset="1" stop-color="#4a2410"/></linearGradient>
<radialGradient id="plasma" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffffff"/><stop offset="0.35" stop-color="#e6b8ff"/><stop offset="1" stop-color="#8a3cff" stop-opacity="0"/></radialGradient>
<radialGradient id="grapeg" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="#e6ffb0"/><stop offset="1" stop-color="#6aa020"/></radialGradient>
<radialGradient id="eggy" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd54a"/><stop offset="1" stop-color="#f0a020"/></radialGradient>
<marker id="aw" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#fff"/></marker>
<marker id="awy" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#ffd14a"/></marker>
</defs>'''
def BG(): return EX + bg_lab()

def label(x, y, txt, size=46, col="#fff", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" stroke="{K}" stroke-width="7" paint-order="stroke">{txt}</text>'

def arrow(x1, y1, x2, y2, col="#fff", w=10, dash="", m="aw"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#{m})"{d}/>'

def wave(x1, y, x2, amp, wl, col="#7fe0ff", w=10, op=1):
    pts = [f"{x:.0f},{y + amp*math.sin((x - x1)/wl*2*math.pi):.1f}" for x in range(int(x1), int(x2) + 1, 4)]
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

def microwave(cx, cy, w, glow=True):
    h = w * 0.6; x, y = cx - w/2, cy - h/2
    s = f'<g filter="url(#sh)"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{w*0.05:.0f}" fill="url(#mwbody)" stroke="{K}" stroke-width="6"/>'
    s += f'<rect x="{x + w*0.06:.0f}" y="{y + h*0.12:.0f}" width="{w*0.62:.0f}" height="{h*0.76:.0f}" rx="{w*0.03:.0f}" fill="{"url(#mwglow)" if glow else "#2a3038"}" stroke="{K}" stroke-width="5"/>'
    s += f'<rect x="{x + w*0.06:.0f}" y="{y + h*0.12:.0f}" width="{w*0.62:.0f}" height="{h*0.25:.0f}" rx="{w*0.03:.0f}" fill="url(#gloss)" opacity="0.6"/>'
    px = x + w*0.76
    s += f'<rect x="{px:.0f}" y="{y + h*0.14:.0f}" width="{w*0.18:.0f}" height="{h*0.18:.0f}" rx="6" fill="#1d2a33" stroke="{K}" stroke-width="3"/>'
    for r in range(3):
        for c in range(2):
            s += f'<rect x="{px + c*w*0.095:.0f}" y="{y + h*(0.42 + r*0.15):.0f}" width="{w*0.08:.0f}" height="{h*0.1:.0f}" rx="5" fill="#dfe5ea" stroke="{K}" stroke-width="3"/>'
    return s + '</g>'

def bigoven(cx, base, h):
    w = h * 0.5; x, y = cx - w/2, base - h
    s = f'<g filter="url(#sh)"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="16" fill="url(#steel)" stroke="{K}" stroke-width="6"/>'
    s += f'<rect x="{x + w*0.15:.0f}" y="{y + h*0.3:.0f}" width="{w*0.7:.0f}" height="{h*0.25:.0f}" rx="10" fill="#2a3038" stroke="{K}" stroke-width="5"/>'
    for k in range(3):
        s += f'<circle cx="{x + w*(0.25 + k*0.25):.0f}" cy="{y + h*0.15:.0f}" r="{w*0.07:.0f}" fill="#3a4048" stroke="{K}" stroke-width="4"/>'
    s += f'<rect x="{x + w*0.1:.0f}" y="{y + h*0.65:.0f}" width="{w*0.8:.0f}" height="{h*0.28:.0f}" rx="8" fill="none" stroke="#5d656e" stroke-width="4"/>'
    return s + '</g>'

def stick(cx, base, h, col="#ffffff", extra=""):
    r = h * 0.17; hy = base - h + r
    s = f'<g stroke="{K}" stroke-width="{max(4, h*0.035):.0f}" stroke-linecap="round" fill="none">'
    s += f'<line x1="{cx}" y1="{hy + r:.0f}" x2="{cx}" y2="{base - h*0.35:.0f}"/>'
    s += f'<line x1="{cx}" y1="{base - h*0.35:.0f}" x2="{cx - h*0.14:.0f}" y2="{base:.0f}"/><line x1="{cx}" y1="{base - h*0.35:.0f}" x2="{cx + h*0.14:.0f}" y2="{base:.0f}"/>'
    s += f'<line x1="{cx - h*0.18:.0f}" y1="{hy + r + h*0.2:.0f}" x2="{cx + h*0.18:.0f}" y2="{hy + r + h*0.2:.0f}"/></g>'
    s += f'<circle cx="{cx}" cy="{hy:.0f}" r="{r:.0f}" fill="{col}" stroke="{K}" stroke-width="{max(4, h*0.03):.0f}"/>'
    s += f'<circle cx="{cx - r*0.35:.0f}" cy="{hy - r*0.1:.0f}" r="{r*0.1:.1f}" fill="{K}"/><circle cx="{cx + r*0.35:.0f}" cy="{hy - r*0.1:.0f}" r="{r*0.1:.1f}" fill="{K}"/>'
    s += f'<path d="M{cx - r*0.3:.0f} {hy + r*0.35:.0f} q{r*0.3:.0f} {r*0.25:.0f} {r*0.6:.0f} 0" stroke="{K}" stroke-width="{max(3, h*0.02):.0f}" fill="none" stroke-linecap="round"/>'
    return s + extra

def candy(cx, cy, s=1.0, melted=False):
    w, h = 300*s, 110*s; x, y = cx - w/2, cy - h/2
    g = f'<g filter="url(#sh)">'
    if melted:
        g += f'<path d="M{x:.0f} {y + h*0.3:.0f} q{w*0.2:.0f} -{h*0.3:.0f} {w*0.45:.0f} 0 t{w*0.55:.0f} 0 l0 {h*0.5:.0f} q-{w*0.1:.0f} {h*0.9:.0f} -{w*0.18:.0f} 0 q-{w*0.15:.0f} {h*0.6:.0f} -{w*0.3:.0f} 0 q-{w*0.15:.0f} {h*1.0:.0f} -{w*0.3:.0f} 0 q-{w*0.1:.0f} {h*0.5:.0f} -{w*0.22:.0f} 0 Z" fill="url(#choc)" stroke="{K}" stroke-width="5"/>'
        g += f'<rect x="{x + w*0.55:.0f}" y="{y - h*0.05:.0f}" width="{w*0.5:.0f}" height="{h*0.9:.0f}" rx="8" fill="#d1495b" stroke="{K}" stroke-width="5" transform="rotate(8 {cx} {cy})"/>'
    else:
        g += f'<rect x="{x:.0f}" y="{y:.0f}" width="{w*0.55:.0f}" height="{h:.0f}" rx="10" fill="url(#choc)" stroke="{K}" stroke-width="5"/>'
        g += f'<rect x="{x + w*0.45:.0f}" y="{y - 6:.0f}" width="{w*0.55:.0f}" height="{h + 12:.0f}" rx="10" fill="#d1495b" stroke="{K}" stroke-width="5"/>'
    return g + '</g>'

def molecule(cx, cy, r, rot=0, signs=True):
    s = f'<g transform="rotate({rot} {cx} {cy})" filter="url(#shs)">'
    for dx in (-0.85, 0.85):
        s += f'<line x1="{cx}" y1="{cy}" x2="{cx + dx*r:.0f}" y2="{cy + 0.75*r:.0f}" stroke="{K}" stroke-width="{r*0.12:.0f}"/>'
        s += f'<circle cx="{cx + dx*r:.0f}" cy="{cy + 0.75*r:.0f}" r="{r*0.45:.0f}" fill="#f4f6fa" stroke="{K}" stroke-width="{max(3, r*0.07):.0f}"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*0.75:.0f}" fill="#e2504a" stroke="{K}" stroke-width="{max(3, r*0.08):.0f}"/>'
    s += f'<ellipse cx="{cx - r*0.22:.0f}" cy="{cy - r*0.3:.0f}" rx="{r*0.3:.0f}" ry="{r*0.14:.0f}" fill="#fff" opacity="0.5"/>'
    if signs:
        s += f'<text x="{cx}" y="{cy + r*0.25:.0f}" font-size="{r*0.8:.0f}" fill="#fff" text-anchor="middle" stroke="{K}" stroke-width="5" paint-order="stroke">-</text>'
        s += f'<text x="{cx}" y="{cy + r*1.25:.0f}" font-size="{r*0.75:.0f}" fill="#ffd14a" text-anchor="middle" stroke="{K}" stroke-width="5" paint-order="stroke">+</text>'
    return s + '</g>'

def plane(cx, cy, s=1.0, col="#e8eef5"):
    return (f'<g transform="translate({cx} {cy}) scale({s})" filter="url(#shs)"><path d="M-110 0 Q-100 -14 60 -12 L110 0 L60 12 Q-100 14 -110 0 Z" fill="{col}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-10 -8 L-50 -80 L-20 -80 L30 -8 Z M-10 8 L-50 80 L-20 80 L30 8 Z M-95 -4 L-115 -40 L-100 -40 L-80 -4 Z" fill="{col}" stroke="{K}" stroke-width="5"/></g>')

def house(cx, base, s, lit):
    w, h = 120*s, 90*s; x = cx - w/2
    win = "#ffd14a" if lit else "#33404a"
    return (f'<g filter="url(#shs)"><rect x="{x:.0f}" y="{base - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#e9dcc4" stroke="{K}" stroke-width="4"/>'
            f'<path d="M{x - 10*s:.0f} {base - h:.0f} L{cx} {base - h - 60*s:.0f} L{x + w + 10*s:.0f} {base - h:.0f} Z" fill="#b8482e" stroke="{K}" stroke-width="4"/>'
            f'<rect x="{cx - 22*s:.0f}" y="{base - h*0.7:.0f}" width="{44*s:.0f}" height="{36*s:.0f}" fill="{win}" stroke="{K}" stroke-width="3"/></g>')

def bar(x, base, w, h, txt, col="url(#gold)"):
    return (f'<g filter="url(#sh)"><rect x="{x}" y="{base - h}" width="{w}" height="{h}" rx="12" fill="{col}" stroke="{K}" stroke-width="5"/></g>'
            + label(x + w/2, base - h - 24, txt, 56))

# --- cold open ---
b = candy(420, 500, 1.3, True) + label(420, 690, "MELTED CANDY BAR", 48)
b += f'<text x="960" y="600" font-size="320" fill="#ffd14a" text-anchor="middle" stroke="{K}" stroke-width="12" paint-order="stroke">?</text>'
b += microwave(1500, 500, 460) + label(1500, 690, "MICROWAVE OVEN", 48)
b += arrow(640, 500, 800, 500) + arrow(1120, 500, 1250, 500)
page(out("d_question"), "HOW DID WE GET FROM THIS TO THIS?", BG(), b)

b = f'<line x1="960" y1="560" x2="960" y2="830" stroke="{K}" stroke-width="16"/><path d="M890 850 L1030 850 L960 800 Z" fill="#8a6a3a" stroke="{K}" stroke-width="6"/>'
b += f'<line x1="470" y1="600" x2="1450" y2="560" stroke="#c98a1c" stroke-width="20" stroke-linecap="round"/>'
b += f'<path d="M330 600 L610 600 L580 645 L360 645 Z" fill="#c98a1c" stroke="{K}" stroke-width="5"/><path d="M1290 560 L1610 560 L1580 605 L1320 605 Z" fill="#c98a1c" stroke="{K}" stroke-width="5"/>'
b += bigoven(470, 600, 360)
for k, x in enumerate((1330, 1410, 1490, 1570)):
    b += stick(x, 560, 230 + (k % 2) * 14)
b += plaque(470, 930, "ABOUT 6 FEET TALL", 50) + plaque(1450, 930, "ABOUT 750 POUNDS", 50)
page(out("d_heavy"), "AS HEAVY AS FOUR GROWN MEN", BG(), b)

# --- chapter 2 ---
b = f'<g filter="url(#sh)"><path d="M250 760 Q330 560 520 520 Q420 700 250 760 Z" fill="url(#steel)" stroke="{K}" stroke-width="6"/><line x1="380" y1="660" x2="380" y2="840" stroke="{K}" stroke-width="14"/><rect x="320" y="830" width="120" height="30" fill="#5d656e" stroke="{K}" stroke-width="5"/></g>'
for k in range(4):
    b += f'<path d="M{560 + k*120} {440 - k*20} q40 70 0 140" stroke="#7fe0ff" stroke-width="10" fill="none" stroke-linecap="round" transform="rotate(-25 {560 + k*120} {510 - k*20})"/>'
b += plane(1500, 320, 1.4)
for k in range(3):
    b += f'<path d="M{1250 - k*130} {420 + k*40} q-40 60 0 120" stroke="#ffd14a" stroke-width="9" fill="none" stroke-dasharray="14 10" stroke-linecap="round" transform="rotate(-25 {1250 - k*130} {480 + k*40})"/>'
b += label(880, 300, "WAVES GO OUT", 52, "#7fe0ff") + label(1180, 700, "THE ECHO COMES BACK", 52, "#ffd14a")
page(out("d_radar"), "HOW RADAR WORKS", BG(), b)

b = wave(160, 420, 820, 70, 330, "#7fe0ff", 12) + label(490, 300, "LONG WAVES", 56)
b += '<ellipse cx="490" cy="690" rx="190" ry="90" fill="#e8eef5" opacity="0.45" filter="url(#soft)"/>' + label(490, 860, "A BLURRY BLOB", 50, "#ffd14a")
b += wave(1100, 420, 1760, 40, 70, "#7fe0ff", 10) + label(1430, 300, "SHORT WAVES", 56)
b += plane(1430, 690, 1.3) + label(1430, 860, "A SHARP PLANE", 50, "#ffd14a")
b += '<line x1="960" y1="260" x2="960" y2="880" stroke="#fff" stroke-opacity="0.3" stroke-width="4" stroke-dasharray="14 12"/>'
page(out("d_shortwaves"), "SHORTER WAVES SEE SHARPER", BG(), b)

def block(cx, cy, r):
    s = f'<g filter="url(#shs)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#copper)" stroke="{K}" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{r*0.28:.0f}" fill="#3a1a08"/>'
    for k in range(8):
        a = k * math.pi / 4
        s += f'<circle cx="{cx + math.cos(a)*r*0.62:.0f}" cy="{cy + math.sin(a)*r*0.62:.0f}" r="{r*0.14:.0f}" fill="#3a1a08"/>'
    return s + '</g>'
b = "".join(block(430 + (k % 6) * 210, 330 + (k // 6) * 190, 70) for k in range(17))
b += gold_plaque(960, 930, "ABOUT 17 A DAY", 62)
page(out("d_17"), "EACH ONE CARVED BY HAND", BG(), b)

b = bar(430, 850, 300, 26, "17 A DAY", "url(#copper)") + bar(1150, 850, 300, 600, "ABOUT 2,600 A DAY")
b += block(580, 900, 0) if False else ""
b += label(960, 960, "PERCY'S PUNCHED PARTS", 50, "#7fe0ff")
page(out("d_production"), "MAGNETRONS MADE PER DAY", BG(), b)

# --- chapter 3 ---
b = f'<g filter="url(#sh)"><ellipse cx="560" cy="560" rx="230" ry="300" fill="#fbf3e2" stroke="{K}" stroke-width="7"/><ellipse cx="560" cy="600" rx="150" ry="170" fill="url(#eggy)" stroke="{K}" stroke-width="5"/></g>'
for a in (0, 60, 120, 180, 240, 300):
    x, y = 560 + math.cos(math.radians(a)) * 80, 600 + math.sin(math.radians(a)) * 90
    b += arrow(560, 600, x, y, "#ffffff", 8)
b += label(560, 940, "STEAM BUILDS UP INSIDE", 50) + arrow(860, 560, 1080, 560, "#ffd14a", 14, m="awy")
star = " ".join(f"{1420 + math.cos(k*math.pi/9)*(260 if k % 2 == 0 else 130):.0f},{560 + math.sin(k*math.pi/9)*(260 if k % 2 == 0 else 130):.0f}" for k in range(18))
b += f'<polygon points="{star}" fill="#ffd14a" stroke="{K}" stroke-width="8" filter="url(#sh)"/>' + label(1420, 600, "BANG!", 120, "#d1495b")
page(out("d_egg"), "WHY THE EGG EXPLODED", BG(), b)

b = f'<g filter="url(#sh)" transform="rotate(-4 960 520)"><rect x="620" y="230" width="680" height="560" rx="10" fill="#fbf3e2" stroke="{K}" stroke-width="6"/>'
b += f'<rect x="760" y="330" width="400" height="250" rx="12" fill="none" stroke="#2b3a7a" stroke-width="7"/><rect x="800" y="380" width="230" height="160" fill="none" stroke="#2b3a7a" stroke-width="5"/>'
b += "".join(f'<path d="M{1060} {400 + k*40} l50 0" stroke="#2b3a7a" stroke-width="6"/>' for k in range(4))
b += "".join(f'<path d="M700 {640 + k*36} q150 -16 300 0 t300 0" stroke="#9aa0ad" stroke-width="5" fill="none"/>' for k in range(3)) + '</g>'
b += gold_plaque(960, 900, "FILED: 8 OCTOBER 1945", 58)
page(out("d_patent"), "THE MICROWAVE PATENT", BG(), b)

b = microwave(600, 540, 520) + f'<text x="1350" y="680" font-size="380" fill="url(#gold)" text-anchor="middle" stroke="{K}" stroke-width="12" paint-order="stroke" filter="url(#sh)">$2</text>'
b += label(1350, 860, "REPORTEDLY", 54, "#ffd14a")
page(out("d_bonus"), "PERCY'S PATENT BONUS", BG(), b)

# --- chapter 4 ---
b = plaque(430, 520, "RADAR", 90, "url(#blue3d)") + label(700, 550, "+", 130) + plaque(980, 520, "RANGE", 90)
b += label(1240, 550, "=", 130) + gold_plaque(1560, 540, "RADARANGE", 66)
b += label(980, 760, "(AN OLD WORD FOR A COOKER)", 46, "#cfe8ee")
page(out("d_name"), "THE WINNING NAME", BG(), b)

b = bigoven(520, 820, 520)
b += f'<g filter="url(#sh)"><path d="M820 330 L1220 330 L1220 480 L820 480 L760 405 Z" fill="#fbf3e2" stroke="{K}" stroke-width="6"/><circle cx="795" cy="405" r="13" fill="{K}"/></g>'
b += f'<text x="1010" y="428" font-size="62" fill="#d1495b" text-anchor="middle">THOUSANDS</text>'
b += f'<g filter="url(#sh)"><path d="M1290 760 L1330 660 L1520 640 L1600 700 L1720 720 L1720 790 L1290 790 Z" fill="#d1495b" stroke="{K}" stroke-width="6"/>'
b += f'<circle cx="1390" cy="800" r="45" fill="#2a3038" stroke="{K}" stroke-width="6"/><circle cx="1640" cy="800" r="45" fill="#2a3038" stroke="{K}" stroke-width="6"/>'
b += f'<path d="M1360 700 L1380 670 L1500 660 L1550 700 Z" fill="#bfe6f5" stroke="{K}" stroke-width="4"/></g>'
b += label(1060, 720, "MORE THAN", 60, "#ffd14a") + label(1505, 920, "A NEW CAR", 52)
page(out("d_price"), "MORE THAN A BRAND-NEW CAR", BG(), b)

b = microwave(700, 560, 520, glow=False).replace("url(#mwbody)", "#b07a44")
b += f'<g filter="url(#sh)" transform="rotate(-8 1350 520)"><path d="M1150 430 L1550 430 L1550 610 L1150 610 L1090 520 Z" fill="#fbf3e2" stroke="{K}" stroke-width="6"/><circle cx="1130" cy="520" r="14" fill="{K}"/></g>'
b += f'<text x="1355" y="560" font-size="120" fill="#d1495b" text-anchor="middle" transform="rotate(-8 1350 520)" stroke="{K}" stroke-width="5" paint-order="stroke">$495</text>'
b += label(700, 870, "IT FITS ON THE COUNTER", 50, "#ffd14a")
page(out("d_495"), "1967: THE COUNTERTOP OVEN", BG(), b)

b = label(480, 330, "1986", 80, "#ffd14a") + label(1400, 330, "1997", 80, "#ffd14a")
for k in range(4): b += house(330 + k * 100, 620, 0.75, k == 0)
for k in range(10): b += house(1080 + (k % 5) * 160, 560 + (k // 5) * 200, 0.75, k != 9)
b += label(480, 800, "ABOUT 1 IN 4 HOMES", 52) + label(1400, 1000 - 40, "ABOUT 9 IN 10 HOMES", 52)
b += '<line x1="900" y1="260" x2="900" y2="900" stroke="#fff" stroke-opacity="0.3" stroke-width="4" stroke-dasharray="14 12"/>'
page(out("d_adoption"), "HOMES WITH A MICROWAVE", BG(), b)

b = bigoven(560, 860, 600) + microwave(1380, 760, 300) + arrow(800, 600, 1160, 700, "#ffd14a", 14, m="awy")
b += label(560, 960, "1947: ABOUT 750 LB", 50) + label(1380, 960, "TODAY: ONE HAND", 50)
page(out("d_shrink"), "FROM MONSTER TO BOX", BG(), b)

# --- chapter 5 ---
b = f'<g filter="url(#sh)"><rect x="360" y="270" width="1200" height="600" rx="30" fill="#2a3038" stroke="#c9d0d8" stroke-width="18"/></g>'
b += f'<rect x="1580" y="470" width="140" height="200" rx="16" fill="url(#copper)" stroke="{K}" stroke-width="6"/>' + label(1650, 730, "MAGNETRON", 40)
pts = [(1560, 560), (1180, 280), (800, 860), (420, 330), (700, 860), (1100, 280), (1500, 860)]
b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="#7fe0ff" stroke-width="10" stroke-linejoin="round" stroke-dasharray="26 12"/>'
b += f'<ellipse cx="960" cy="800" rx="260" ry="40" fill="#5d656e" stroke="{K}" stroke-width="5"/><ellipse cx="960" cy="770" rx="140" ry="40" fill="#e2504a" stroke="{K}" stroke-width="5"/>'
page(out("d_box"), "BOUNCING AROUND THE BOX", BG(), b)

b = molecule(960, 470, 230) + label(1340, 420, "MINUS END", 52, "#ffffff", "start") + label(1300, 830, "PLUS END", 52, "#ffd14a", "start")
page(out("d_molecule"), "A WATER MOLECULE", BG(), b)

b = "".join(arrow(380 + k * 150, 760, 380 + k * 150, 360, "#7fe0ff", 14) for k in range(4))
b += "".join(arrow(1080 + k * 150, 360, 1080 + k * 150, 760, "#ffd14a", 14, m="awy") for k in range(4))
b += f'<path d="M880 560 q80 -70 160 0" stroke="#fff" stroke-width="10" fill="none" marker-end="url(#aw)"/><path d="M1040 610 q-80 70 -160 0" stroke="#fff" stroke-width="10" fill="none" marker-end="url(#aw)"/>'
b += gold_plaque(960, 900, "ABOUT 2.45 BILLION TIMES A SECOND", 50)
page(out("d_flip"), "THE FIELD FLIPS", BG(), b)

b = ""
for r in range(2):
    for c in range(5):
        cx, cy = 400 + c * 280, 380 + r * 300
        b += molecule(cx, cy, 70, 30 if (r + c) % 2 else -30, False)
        b += f'<path d="M{cx - 90} {cy - 40} a100 100 0 0 1 180 0" stroke="#7fe0ff" stroke-width="7" fill="none" marker-end="url(#aw)"/>'
page(out("d_twist"), "TWIST... AND TWIST BACK", BG(), b)

b = '<ellipse cx="960" cy="560" rx="700" ry="330" fill="#ff7a3a" opacity="0.25" filter="url(#glow)"/>'
rr = random.Random(7)
for k in range(14):
    cx, cy = 360 + rr.random() * 1200, 330 + rr.random() * 460
    b += molecule(cx, cy, 52, rr.randint(-80, 80), False)
    b += "".join(f'<path d="M{cx + 70 + j*16:.0f} {cy - 20 + j*18:.0f} l22 0" stroke="#ffd14a" stroke-width="6" stroke-linecap="round"/>' for j in range(3))
page(out("d_heat"), "ALL THAT BUMPING = HEAT", BG(), b)

b = f'<g filter="url(#sh)"><rect x="860" y="230" width="200" height="640" rx="12" fill="#3a4048" stroke="{K}" stroke-width="6"/></g>'
b += "".join(f'<circle cx="{890 + (k % 5) * 35}" cy="{260 + (k // 5) * 35}" r="10" fill="#0b1418"/>' for k in range(90))
b += wave(160, 440, 830, 80, 330, "#ff8a5a", 16) + label(480, 320, "MICROWAVE: ABOUT 12 CM", 50, "#ff8a5a")
b += label(480, 590, "TOO BIG FOR THE HOLES", 46)
b += wave(140, 720, 1780, 14, 26, "#ffe27a", 7) + label(1400, 640, "LIGHT: TINY WAVES PASS", 50, "#ffe27a")
page(out("d_mesh"), "THE DOOR MESH", BG(), b)

b = f'<ellipse cx="960" cy="590" rx="620" ry="300" fill="#f4f6fa" stroke="{K}" stroke-width="7" filter="url(#sh)"/>'
for r in range(4):
    for c in range(7):
        x, y = 480 + c * 160, 420 + r * 110
        if ((x - 960) / 600) ** 2 + ((y - 590) / 290) ** 2 < 0.9:
            hot = (r + c) % 2 == 0
            b += f'<circle cx="{x}" cy="{y}" r="46" fill="{"#ff5a3a" if hot else "#4aa8ff"}" opacity="0.8"/>'
b += label(560, 960, "HOT", 56, "#ff8a5a") + label(1360, 960, "COLD", 56, "#7fc8ff")
page(out("d_hotspots"), "HOT SPOTS AND COLD SPOTS", BG(), b)

b = label(500, 300, "ICE", 70, "#bfe6ff") + label(1420, 300, "WATER", 70, "#7fe0ff")
for r in range(3):
    for c in range(3):
        cx, cy = 360 + c * 140, 420 + r * 150
        b += f'<line x1="{cx}" y1="{cy}" x2="{cx + 140}" y2="{cy}" stroke="#bfe6ff" stroke-width="5" stroke-dasharray="10 8"/>' if c < 2 else ""
        b += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy + 150}" stroke="#bfe6ff" stroke-width="5" stroke-dasharray="10 8"/>' if r < 2 else ""
        b += molecule(cx, cy, 44, 0, False)
rr = random.Random(3)
for k in range(9):
    cx, cy = 1250 + (k % 3) * 160 + rr.randint(-20, 20), 430 + (k // 3) * 150 + rr.randint(-20, 20)
    b += molecule(cx, cy, 44, rr.randint(-70, 70), False) + f'<path d="M{cx - 55} {cy - 30} a60 60 0 0 1 110 0" stroke="#7fe0ff" stroke-width="5" fill="none" marker-end="url(#aw)"/>'
b += label(500, 940, "LOCKED IN A CRYSTAL", 48) + label(1420, 940, "FREE TO TWIST", 48)
page(out("d_ice"), "WHY ICE IS STUBBORN", BG(), b)

# --- chapter 6 ---
b = f'<g filter="url(#sh)"><rect x="300" y="420" width="1320" height="240" rx="18" fill="url(#choc)" stroke="{K}" stroke-width="7"/></g>'
b += "".join(f'<line x1="{300 + k*165}" y1="420" x2="{300 + k*165}" y2="660" stroke="#3a1a08" stroke-width="5"/>' for k in range(1, 8))
for x in (560, 960, 1360):
    b += f'<ellipse cx="{x}" cy="540" rx="80" ry="60" fill="#c98058" stroke="#3a1a08" stroke-width="4"/>'
b += wave(360, 300, 1560, 70, 800, "#7fe0ff", 10, 0.9)
b += f'<path d="M560 740 L560 780 L960 780 L960 740" stroke="#ffd14a" stroke-width="8" fill="none"/>' + label(760, 860, "ABOUT 6 CM", 60, "#ffd14a")
b += label(1320, 860, "= HALF A WAVE", 60)
page(out("d_choc"), "THE CHOCOLATE TRICK", BG(), b)

b = gold_plaque(560, 520, "12 CM", 110) + label(960, 560, "x", 150) + gold_plaque(1380, 520, "2.45 BILLION", 90)
b += label(560, 720, "ONE WHOLE WAVE", 50) + label(1380, 720, "WAVES EVERY SECOND", 50)
page(out("d_math"), "DO THE MATHS", BG(), b)

b = '<rect x="0" y="470" width="1920" height="120" fill="#fff6c8" opacity="0.35" filter="url(#glow)"/>' + arrow(140, 530, 1780, 530, "#fff6c8", 26)
b += gold_plaque(960, 760, "ABOUT 300,000 KM PER SECOND", 62)
page(out("d_light"), "THE SPEED OF LIGHT!", BG(), b)

b = f'<g filter="url(#sh)"><path d="M700 380 a170 200 0 0 0 0 400 Z" fill="url(#grapeg)" stroke="{K}" stroke-width="6"/><path d="M1220 380 a170 200 0 0 1 0 400 Z" fill="url(#grapeg)" stroke="{K}" stroke-width="6"/></g>'
b += "".join(wave(720, 470 + k * 70, 1200, 18, 60, "#7fe0ff", 6, 0.9) for k in range(4))
b += '<circle cx="960" cy="580" r="150" fill="url(#plasma)"/>' + label(960, 880, "THE ENERGY BURSTS OUT AS PLASMA", 50, "#e6b8ff")
page(out("d_grape"), "GRAPE PLASMA (2019 STUDY)", BG(), b)

b = microwave(540, 520, 520) + label(540, 800, "MICROWAVE OVEN", 50) + gold_plaque(540, 910, "2.45 GHZ", 56)
b += f'<g filter="url(#sh)"><rect x="1220" y="500" width="400" height="110" rx="24" fill="#f4f6fa" stroke="{K}" stroke-width="6"/>'
b += "".join(f'<line x1="{1280 + k*140}" y1="500" x2="{1260 + k*140}" y2="360" stroke="{K}" stroke-width="12" stroke-linecap="round"/>' for k in range(3))
b += "".join(f'<circle cx="{1270 + k*40}" cy="555" r="10" fill="#3ac46a"/>' for k in range(3)) + '</g>'
b += "".join(f'<path d="M{1420 - 50 - k*45} {300 - k*30} a{70 + k*45} {70 + k*45} 0 0 1 {100 + k*90} 0" stroke="#7fe0ff" stroke-width="10" fill="none" stroke-linecap="round"/>' for k in range(3))
b += label(1420, 800, "WI-FI ROUTER", 50) + gold_plaque(1420, 910, "2.4 GHZ", 56)
page(out("d_wifi"), "ALMOST THE SAME WAVE", BG(), b)

b = stick(560, 860, 460)
b += gold_plaque(1260, 440, "WELL OVER 100 PATENTS", 58) + plaque(1260, 660, "NATIONAL INVENTORS", 54, "url(#blue3d)") + plaque(1260, 780, "HALL OF FAME", 54, "url(#blue3d)")
page(out("d_hall"), "PERCY SPENCER", BG(), b)
print("cards written to", D)
