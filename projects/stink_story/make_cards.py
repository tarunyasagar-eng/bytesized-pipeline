"""Great Stink diagram cards (D: shots). Writes cards/<id>.html; render with pipeline/render_cards.py projects/stink_story.
Look: dark Victorian brick-and-river background, murky brown Thames, green stink, gold plaques. Keep the bottom ~150 px calm for captions.
Any stickman drawn here follows the channel rule: plain round white head, dot eyes, small mouth."""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from cardkit import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards"); os.makedirs(D, exist_ok=True)
def out(cid): return os.path.join(D, cid + ".html")
K = "#1b1410"
EX = '''<defs>
<linearGradient id="riv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6a3a"/><stop offset="1" stop-color="#4a3418"/></linearGradient>
<linearGradient id="clean" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ab0e0"/><stop offset="1" stop-color="#1f5f8a"/></linearGradient>
<linearGradient id="brick" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d0704a"/><stop offset="1" stop-color="#8a3a22"/></linearGradient>
<linearGradient id="sewer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a5028"/><stop offset="1" stop-color="#3a2a10"/></linearGradient>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbf3e2"/><stop offset="1" stop-color="#e4d3ad"/></linearGradient>
<radialGradient id="stinkg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#9adf5a" stop-opacity="0.8"/><stop offset="1" stop-color="#4a8a20" stop-opacity="0"/></radialGradient>
<marker id="aw" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#fff"/></marker>
<marker id="awy" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#ffd14a"/></marker>
<marker id="awb" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#c8a060"/></marker>
</defs>'''


def bg_vic():
    s = ('<linearGradient id="vb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a22"/><stop offset="1" stop-color="#12140e"/></linearGradient>'
         '<rect width="1920" height="1080" fill="url(#vb)"/>')
    for r, y in enumerate(range(0, 1080, 54)):
        off = 0 if r % 2 else 60
        s += f'<path d="M0 {y} L1920 {y}" stroke="#6a5a3a" stroke-opacity="0.12" stroke-width="3"/>'
        s += "".join(f'<path d="M{x} {y} L{x} {y + 54}" stroke="#6a5a3a" stroke-opacity="0.12" stroke-width="3"/>' for x in range(off, 1920, 120))
    return EX + s + '<rect width="1920" height="1080" fill="url(#spot)" opacity="0.5"/>'
BG = bg_vic


def label(x, y, txt, size=46, col="#fff", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" stroke="{K}" stroke-width="7" paint-order="stroke">{txt}</text>'


def arrow(x1, y1, x2, y2, col="#fff", w=10, m="aw", dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#{m})"{d}/>'


def stink(cx, cy, s=1.0):
    g = f'<ellipse cx="{cx}" cy="{cy}" rx="{140*s:.0f}" ry="{90*s:.0f}" fill="url(#stinkg)"/>'
    for k in range(3):
        x = cx - 60*s + k*60*s
        g += f'<path d="M{x:.0f} {cy + 50*s:.0f} q{-30*s:.0f} {-40*s:.0f} 0 {-80*s:.0f} t0 {-80*s:.0f}" stroke="#9adf5a" stroke-width="{12*s:.0f}" fill="none" stroke-linecap="round" opacity="0.9"/>'
    return g


def river_band(y, h, fill="url(#riv)", x1=0, x2=1920):
    pts = " ".join(f"{x},{y + 10*math.sin(x/90):.0f}" for x in range(x1, x2 + 1, 20))
    pts2 = " ".join(f"{x},{y + h + 10*math.sin(x/110 + 1):.0f}" for x in range(x2, x1 - 1, -20))
    return f'<polygon points="{pts} {pts2}" fill="{fill}" stroke="{K}" stroke-width="5"/>'


def house(cx, base, s=1.0, col="#c9a27a", roof="#7a3a2a"):
    w, h = 170*s, 150*s; x = cx - w/2
    return (f'<g filter="url(#shs)"><rect x="{x:.0f}" y="{base - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{col}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M{x - 12*s:.0f} {base - h:.0f} L{cx} {base - h - 70*s:.0f} L{x + w + 12*s:.0f} {base - h:.0f} Z" fill="{roof}" stroke="{K}" stroke-width="5"/>'
            f'<rect x="{x + w*0.62:.0f}" y="{base - h - 60*s:.0f}" width="{20*s:.0f}" height="{40*s:.0f}" fill="#5a4a3a" stroke="{K}" stroke-width="4"/>'
            f'<rect x="{x + w*0.15:.0f}" y="{base - h*0.75:.0f}" width="{w*0.25:.0f}" height="{h*0.3:.0f}" fill="#ffd98a" stroke="{K}" stroke-width="4"/>'
            f'<rect x="{x + w*0.58:.0f}" y="{base - h*0.55:.0f}" width="{w*0.25:.0f}" height="{h*0.55:.0f}" fill="#4a2a18" stroke="{K}" stroke-width="4"/></g>')


def stick(cx, base, h, col="#ffffff", hat=None, sad=False):
    r = h * 0.17; hy = base - h + r
    s = f'<g stroke="{K}" stroke-width="{max(4, h*0.035):.0f}" stroke-linecap="round" fill="none">'
    s += f'<line x1="{cx}" y1="{hy + r:.0f}" x2="{cx}" y2="{base - h*0.35:.0f}"/>'
    s += f'<line x1="{cx}" y1="{base - h*0.35:.0f}" x2="{cx - h*0.14:.0f}" y2="{base:.0f}"/><line x1="{cx}" y1="{base - h*0.35:.0f}" x2="{cx + h*0.14:.0f}" y2="{base:.0f}"/>'
    s += f'<line x1="{cx - h*0.18:.0f}" y1="{hy + r + h*0.2:.0f}" x2="{cx + h*0.18:.0f}" y2="{hy + r + h*0.2:.0f}"/></g>'
    s += f'<circle cx="{cx}" cy="{hy:.0f}" r="{r:.0f}" fill="{col}" stroke="{K}" stroke-width="{max(4, h*0.03):.0f}"/>'
    s += f'<circle cx="{cx - r*0.35:.0f}" cy="{hy - r*0.1:.0f}" r="{r*0.1:.1f}" fill="{K}"/><circle cx="{cx + r*0.35:.0f}" cy="{hy - r*0.1:.0f}" r="{r*0.1:.1f}" fill="{K}"/>'
    q = -r*0.25 if sad else r*0.25
    s += f'<path d="M{cx - r*0.3:.0f} {hy + r*0.4:.0f} q{r*0.3:.0f} {q:.0f} {r*0.6:.0f} 0" stroke="{K}" stroke-width="{max(3, h*0.02):.0f}" fill="none" stroke-linecap="round"/>'
    if hat:
        s += (f'<rect x="{cx - r*0.75:.0f}" y="{hy - r*2.0:.0f}" width="{r*1.5:.0f}" height="{r*1.2:.0f}" fill="{hat}" stroke="{K}" stroke-width="4"/>'
              f'<rect x="{cx - r*1.15:.0f}" y="{hy - r*0.9:.0f}" width="{r*2.3:.0f}" height="{r*0.22:.0f}" fill="{hat}" stroke="{K}" stroke-width="4"/>')
    return s


def glass(cx, base, h, fill="url(#riv)"):
    w = h * 0.55
    return (f'<g filter="url(#sh)"><path d="M{cx - w/2:.0f} {base - h:.0f} L{cx - w*0.4:.0f} {base:.0f} L{cx + w*0.4:.0f} {base:.0f} L{cx + w/2:.0f} {base - h:.0f} Z" fill="#dfefff" fill-opacity="0.35" stroke="#fff" stroke-width="6"/>'
            f'<path d="M{cx - w*0.47:.0f} {base - h*0.8:.0f} L{cx - w*0.4:.0f} {base:.0f} L{cx + w*0.4:.0f} {base:.0f} L{cx + w*0.47:.0f} {base - h*0.8:.0f} Z" fill="{fill}"/>'
            f'<rect x="{cx - w*0.35:.0f}" y="{base - h*0.95:.0f}" width="{w*0.12:.0f}" height="{h*0.7:.0f}" fill="#fff" opacity="0.35"/></g>')


def nose(cx, cy, s=1.0):
    return (f'<g filter="url(#sh)"><path d="M{cx:.0f} {cy - 200*s:.0f} Q{cx + 40*s:.0f} {cy - 40*s:.0f} {cx + 130*s:.0f} {cy + 80*s:.0f} '
            f'Q{cx + 140*s:.0f} {cy + 150*s:.0f} {cx + 60*s:.0f} {cy + 150*s:.0f} Q{cx + 20*s:.0f} {cy + 170*s:.0f} {cx - 40*s:.0f} {cy + 140*s:.0f} '
            f'Q{cx - 70*s:.0f} {cy + 60*s:.0f} {cx - 20*s:.0f} {cy - 40*s:.0f} Z" fill="#fbf3e2" stroke="{K}" stroke-width="7"/>'
            f'<ellipse cx="{cx + 40*s:.0f}" cy="{cy + 125*s:.0f}" rx="{28*s:.0f}" ry="{14*s:.0f}" fill="{K}"/></g>')


def bacterium(cx, cy, s=1.0, rot=0):
    g = f'<g transform="rotate({rot} {cx} {cy})" filter="url(#shs)"><path d="M{cx - 70*s:.0f} {cy:.0f} Q{cx:.0f} {cy - 70*s:.0f} {cx + 70*s:.0f} {cy - 10*s:.0f}" stroke="#7ac850" stroke-width="{52*s:.0f}" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M{cx - 70*s:.0f} {cy:.0f} Q{cx:.0f} {cy - 70*s:.0f} {cx + 70*s:.0f} {cy - 10*s:.0f}" stroke="#c8f09a" stroke-width="{16*s:.0f}" fill="none" stroke-linecap="round" opacity="0.6"/>'
    g += f'<path d="M{cx + 80*s:.0f} {cy - 10*s:.0f} q{50*s:.0f} {10*s:.0f} {70*s:.0f} {-30*s:.0f} t{60*s:.0f} {-10*s:.0f}" stroke="#7ac850" stroke-width="{7*s:.0f}" fill="none" stroke-linecap="round"/></g>'
    return g


def london_map(x, y, w, h, colour=None):
    """A simple map: land, the winding Thames left to right, blocks of streets. colour(i, cx, cy) -> fill for each block."""
    s = f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="url(#paper)" stroke="{K}" stroke-width="6"/>'
    rv = lambda t: y + h*0.55 + h*0.12*math.sin(t*6.3*1.2)
    blocks = ""
    rr = random.Random(5); i = 0
    for gx in range(int(x + 40), int(x + w - 60), 70):
        for gy in range(int(y + 30), int(y + h - 50), 60):
            t = (gx + 27 - x) / w
            if abs(gy + 21 - rv(t)) < 62: continue
            col = colour(i, gx, gy) if colour else "#d8c8a0"
            blocks += f'<rect x="{gx}" y="{gy}" width="54" height="42" rx="5" fill="{col}" stroke="#8a7a5a" stroke-width="2"/>'; i += 1
    pts = " ".join(f"{x + w*t:.0f},{rv(t):.0f}" for t in [k/60 for k in range(61)])
    s += blocks + f'<polyline points="{pts}" fill="none" stroke="#5a8ab0" stroke-width="44" stroke-linecap="round"/>'
    return s + '</g>'


def card_shape(cx, cy, w, h, txt_lines, size=54, rot=0, fill="url(#paper)", col=K):
    s = f'<g filter="url(#sh)" transform="rotate({rot} {cx} {cy})"><rect x="{cx - w/2:.0f}" y="{cy - h/2:.0f}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{K}" stroke-width="6"/>'
    for k, t in enumerate(txt_lines):
        s += f'<text x="{cx}" y="{cy - (len(txt_lines) - 1)*size*0.6 + k*size*1.2 + size*0.35:.0f}" font-size="{size}" fill="{col}" text-anchor="middle">{t}</text>'
    return s + '</g>'


def tunnel_section(cx, cy, r, fill="url(#sewer)", lbl=None):
    s = f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{r + 26}" fill="url(#brick)" stroke="{K}" stroke-width="6"/>'
    for k in range(24):
        a = k * math.pi / 12
        s += f'<line x1="{cx + math.cos(a)*r:.0f}" y1="{cy + math.sin(a)*r:.0f}" x2="{cx + math.cos(a)*(r + 26):.0f}" y2="{cy + math.sin(a)*(r + 26):.0f}" stroke="#5a2a14" stroke-width="3"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2a1e14" stroke="{K}" stroke-width="5"/>'
    s += f'<path d="M{cx - r*0.85:.0f} {cy + r*0.5:.0f} A{r} {r} 0 0 0 {cx + r*0.85:.0f} {cy + r*0.5:.0f} Z" fill="{fill}"/>'
    return s + '</g>' + (label(cx, cy + r + 90, lbl, 44) if lbl else "")


def toilet(cx, base, s=1.0):
    return (f'<g filter="url(#sh)"><rect x="{cx - 50*s:.0f}" y="{base - 330*s:.0f}" width="{100*s:.0f}" height="{70*s:.0f}" rx="8" fill="#8a5a2a" stroke="{K}" stroke-width="5"/>'
            f'<line x1="{cx + 40*s:.0f}" y1="{base - 260*s:.0f}" x2="{cx + 40*s:.0f}" y2="{base - 170*s:.0f}" stroke="#c9c9c9" stroke-width="5"/><circle cx="{cx + 40*s:.0f}" cy="{base - 165*s:.0f}" r="{9*s:.0f}" fill="#c9c9c9" stroke="{K}" stroke-width="3"/>'
            f'<line x1="{cx - 20*s:.0f}" y1="{base - 260*s:.0f}" x2="{cx - 20*s:.0f}" y2="{base - 140*s:.0f}" stroke="#c9c9c9" stroke-width="{10*s:.0f}"/>'
            f'<path d="M{cx - 90*s:.0f} {base - 140*s:.0f} L{cx + 90*s:.0f} {base - 140*s:.0f} Q{cx + 80*s:.0f} {base - 60*s:.0f} {cx + 30*s:.0f} {base - 50*s:.0f} L{cx + 40*s:.0f} {base:.0f} L{cx - 40*s:.0f} {base:.0f} L{cx - 30*s:.0f} {base - 50*s:.0f} Q{cx - 80*s:.0f} {base - 60*s:.0f} {cx - 90*s:.0f} {base - 140*s:.0f} Z" fill="#f4f6fa" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{cx - 60*s:.0f} {base - 120*s:.0f} q{60*s:.0f} {30*s:.0f} {120*s:.0f} 0" stroke="#4a7ab0" stroke-width="{8*s:.0f}" fill="none"/></g>')


# ======================= cold open =======================
b = ""
for k, (x0, d) in enumerate(((420, 15), (1060, 2))):
    b += f'<g filter="url(#sh)"><rect x="{x0}" y="300" width="460" height="460" rx="20" fill="url(#paper)" stroke="{K}" stroke-width="6"/>'
    b += f'<rect x="{x0}" y="300" width="460" height="110" rx="20" fill="#b8283c" stroke="{K}" stroke-width="6"/>'
    b += f'<text x="{x0 + 230}" y="380" font-size="64" fill="#fff" text-anchor="middle">{"JULY" if k == 0 else "AUGUST"}</text>'
    b += f'<text x="{x0 + 230}" y="640" font-size="230" fill="{K}" text-anchor="middle">{d}</text></g>'
b += arrow(900, 530, 1040, 530, "#ffd14a", 16, "awy") + gold_plaque(960, 890, "JUST 18 DAYS", 66)
page(out("d_18days"), "A NEW LAW IN 18 DAYS", BG(), b)

b = river_band(520, 160, x1=180, x2=620) + stink(400, 430, 1.0)
b += nose(960, 520, 1.1) + f'<text x="1110" y="420" font-size="200" fill="#ffd14a" stroke="{K}" stroke-width="10" paint-order="stroke">?</text>'
b += f'<rect x="1280" y="380" width="460" height="200" fill="#5a4a3a" stroke="{K}" stroke-width="5"/>'
b += "".join(house(1330 + k*120, 380, 0.55) for k in range(4))
b += tunnel_section(1510, 690, 90)
b += label(400, 800, "WHAT WAS IN IT?", 46) + label(960, 820, "CAN A SMELL KILL?", 46) + label(1510, 880, "A HIDDEN WORLD", 46)
page(out("d_questions"), "THREE BIG QUESTIONS", BG(), b)

# ======================= chapter 1 =======================
b = f'<rect x="0" y="600" width="1920" height="480" fill="#4a3420"/>' + house(960, 600, 1.9)
b += f'<g filter="url(#sh)"><rect x="820" y="660" width="280" height="260" fill="#2a1e10" stroke="{K}" stroke-width="7"/>'
b += f'<rect x="830" y="780" width="260" height="130" fill="url(#sewer)"/></g>' + arrow(1010, 560, 960, 770, "#c8a060", 14, "awb", "26 14")
b += label(1350, 820, "THE CESSPIT", 64, "#ffd14a", "start")
page(out("d_cesspit"), "A HOLE UNDER THE HOUSE", BG(), b)

b = toilet(470, 860, 1.6)
b += "".join(f'<path d="M{620 + k*70} {520 + k*25} q40 40 0 80" stroke="#7fc8ff" stroke-width="12" fill="none" stroke-linecap="round"/>' for k in range(3))
b += arrow(820, 640, 1080, 640, "#ffd14a", 16, "awy")
b += f'<g filter="url(#sh)"><rect x="1150" y="560" width="520" height="320" fill="#2a1e10" stroke="{K}" stroke-width="7"/><rect x="1160" y="600" width="500" height="270" fill="url(#sewer)"/></g>'
b += "".join(f'<path d="M{1180 + k*110} 600 q20 -60 50 -10 q30 -70 60 0" fill="#6a5028" stroke="{K}" stroke-width="4"/>' for k in range(5))
b += label(470, 950, "LOTS OF WATER", 50) + label(1410, 950, "THE CESSPIT OVERFLOWS", 50, "#ffd14a")
page(out("d_flush"), "THE FLUSHING PROBLEM", BG(), b)

b = f'<path d="M0 360 L1920 760 L1920 1080 L0 1080 Z" fill="#4a3a26"/>'
for k in range(4):
    x = 200 + k*330; y = 360 + (x/1920)*400
    b += house(x, y + 10, 0.9)
    b += f'<path d="M{x} {y + 20} L{x} {y + 70} L1500 {360 + (1500/1920)*400 + 40}" stroke="#8a7a5a" stroke-width="14" fill="none" stroke-dasharray="1 0"/>'
b += river_band(800, 160, x1=1380, x2=1920)
b += label(1660, 760, "THE THAMES", 56, "#7fc8ff")
page(out("d_sewers"), "DOWNHILL... INTO THE RIVER", BG(), b)

b = glass(960, 860, 520) + label(960, 960, "AN OPAQUE, PALE BROWN FLUID", 56, "#ffd14a")
b += card_shape(1460, 520, 220, 150, [""], 40, -12) + f'<path d="M1440 600 l0 120" stroke="#ffd14a" stroke-width="6" stroke-dasharray="10 10"/>'
page(out("d_brown"), "FARADAY'S VERDICT, 1855", BG(), b)

b = f'<g filter="url(#sh)"><rect x="360" y="220" width="1200" height="720" rx="10" fill="url(#paper)" stroke="{K}" stroke-width="7"/></g>'
b += f'<rect x="400" y="700" width="1120" height="200" fill="#8a6a3a" stroke="{K}" stroke-width="4"/>'
b += stick(720, 760, 380, hat="#3a3a3a")
b += card_shape(880, 540, 120, 80, [""], 30, 8)
# Father Thames: a grumpy stickman with a muddy beard, rising from the river
b += f'<circle cx="1220" cy="500" r="80" fill="#fff" stroke="{K}" stroke-width="6"/><circle cx="1192" cy="490" r="9" fill="{K}"/><circle cx="1248" cy="490" r="9" fill="{K}"/>'
b += f'<path d="M1190 530 q30 -16 60 0" stroke="{K}" stroke-width="6" fill="none"/><path d="M1150 540 q70 160 140 0" fill="#6a5028" stroke="{K}" stroke-width="5"/>'
b += f'<path d="M1150 440 l20 -60 l20 50 l30 -70 l25 70 l25 -50 l20 60" fill="#c8a020" stroke="{K}" stroke-width="5"/>'
b += f'<path d="M1100 700 Q1220 560 1340 700" fill="#6a5028" stroke="{K}" stroke-width="6"/>' + stink(1350, 420, 0.7)
page(out("d_cartoon"), "A FAMOUS MAGAZINE CARTOON", BG(), b)

# ======================= chapter 2 =======================
b = '<ellipse cx="960" cy="560" rx="800" ry="260" fill="#3a7a20" opacity="0.35" filter="url(#glow)"/>'
b += f'<text x="960" y="640" font-size="260" fill="#7ac850" text-anchor="middle" stroke="{K}" stroke-width="12" paint-order="stroke" filter="url(#sh)">CHOLERA</text>'
b += "".join(f'<path d="M{560 + k*170} 650 q8 60 0 {90 + (k*37) % 70} " stroke="#7ac850" stroke-width="22" stroke-linecap="round" fill="none"/>' for k in range(6))
page(out("d_cholera"), "A KILLER DISEASE", BG(), b)

rr = random.Random(11)
b = london_map(260, 230, 1400, 680)
b += "".join(f'<circle cx="{300 + rr.random()*1320:.0f}" cy="{270 + rr.random()*600:.0f}" r="9" fill="{K}"/>' for _ in range(220))
b += gold_plaque(960, 960, "TENS OF THOUSANDS OF DEATHS", 54)
page(out("d_deaths"), "CHOLERA IN LONDON", BG(), b)

b = stink(960, 520, 2.4) + gold_plaque(960, 820, "MIASMA = BAD AIR", 80) + label(960, 960, "THE OLD THEORY", 50, "#cfe8a0")
page(out("d_miasma"), "WHAT DOCTORS BELIEVED", BG(), b)

b = f'<g filter="url(#sh)"><path d="M220 760 q80 -140 200 -60 q60 -110 160 -20 q60 -40 90 80 Z" fill="#6a5028" stroke="{K}" stroke-width="6"/></g>' + stink(450, 560, 1.2)
b += arrow(760, 600, 1020, 600, "#9adf5a", 16) + '<ellipse cx="1150" cy="540" rx="150" ry="110" fill="#9adf5a" opacity="0.35" filter="url(#glow)"/>'
b += stick(1400, 820, 400, sad=True) + stink(1400, 380, 0.6)
b += label(450, 900, "ROTTING FILTH", 50) + label(1150, 750, "A POISON FOG", 50, "#9adf5a") + label(1400, 920, "YOU GET SICK?", 50)
page(out("d_fog"), "THE MIASMA IDEA", BG(), b)

def snowmap(pump=False):
    s = f'<g filter="url(#sh)"><rect x="300" y="220" width="1320" height="720" rx="14" fill="url(#paper)" stroke="{K}" stroke-width="6"/></g>'
    for x in (520, 820, 1120, 1420): s += f'<rect x="{x - 22}" y="240" width="44" height="680" fill="#efe4c8" stroke="#a89268" stroke-width="3"/>'
    for y in (420, 700): s += f'<rect x="320" y="{y - 22}" width="1280" height="44" fill="#efe4c8" stroke="#a89268" stroke-width="3"/>'
    px, py = 960, 560
    rr = random.Random(4)
    for _ in range(70):
        a = rr.random()*6.28; d = abs(rr.gauss(0, 150)) + 30
        x, y = px + math.cos(a)*d*1.4, py + math.sin(a)*d*0.8
        if 320 < x < 1600 and 240 < y < 920:
            n = max(1, int(5 - d/80))
            s += "".join(f'<rect x="{x - 14:.0f}" y="{y - k*9:.0f}" width="28" height="6" fill="{K}"/>' for k in range(n))
    if pump:
        s += f'<circle cx="{px}" cy="{py}" r="210" fill="none" stroke="#d1495b" stroke-width="10" stroke-dasharray="24 14"/>'
        s += f'<g filter="url(#sh)"><rect x="{px - 18}" y="{py - 70}" width="36" height="100" rx="8" fill="#2a2a2a" stroke="#ffd14a" stroke-width="5"/><path d="M{px + 18} {py - 50} l60 -20" stroke="#ffd14a" stroke-width="10" stroke-linecap="round"/></g>'
    return s
page(out("d_snowmap"), "JOHN SNOW'S MAP, 1854", BG(), snowmap())
page(out("d_pump"), "ONE PUMP ON BROAD STREET", BG(), snowmap(True) + gold_plaque(960, 990, "THE BROAD STREET PUMP", 50))

# ======================= chapter 3 =======================
b = f'<g filter="url(#sh)"><rect x="880" y="220" width="160" height="560" rx="80" fill="url(#paper)" stroke="{K}" stroke-width="7"/>'
b += f'<rect x="930" y="300" width="60" height="460" rx="30" fill="#e4d3ad"/><rect x="930" y="330" width="60" height="430" rx="30" fill="#d1495b"/>'
b += f'<circle cx="960" cy="830" r="110" fill="#d1495b" stroke="{K}" stroke-width="7"/></g>'
b += "".join(f'<line x1="1040" y1="{320 + k*55}" x2="{1090 if k % 2 else 1070}" y2="{320 + k*55}" stroke="{K}" stroke-width="6"/>' for k in range(8))
b += f'<circle cx="1500" cy="420" r="150" fill="#ffd14a" filter="url(#glow)"/><circle cx="1500" cy="420" r="110" fill="#ffd14a" stroke="{K}" stroke-width="6"/>'
b += label(450, 560, "SUMMER", 80, "#ffd14a") + label(450, 660, "1858", 80, "#ffd14a")
page(out("d_thermo"), "A SCORCHING SUMMER", BG(), b)

b = river_band(640, 240) + stink(500, 520, 1.6) + stink(1400, 520, 1.8) + stink(950, 560, 1.2)
b += gold_plaque(960, 330, "THE GREAT STINK, 1858", 80)
page(out("d_greatstink"), "WHAT THE PAPERS CALLED IT", BG(), b)

b = f'<g filter="url(#sh)"><rect x="240" y="240" width="1440" height="560" rx="18" fill="url(#paper)" stroke="{K}" stroke-width="7"/></g>'
b += f'<text x="960" y="400" font-size="74" fill="{K}" text-anchor="middle">"A STYGIAN POOL, REEKING</text>'
b += f'<text x="960" y="510" font-size="74" fill="{K}" text-anchor="middle">WITH INEFFABLE AND</text>'
b += f'<text x="960" y="620" font-size="74" fill="{K}" text-anchor="middle">INTOLERABLE HORRORS"</text>'
b += f'<text x="1580" y="740" font-size="54" fill="#8a3a22" text-anchor="end">- BENJAMIN DISRAELI, 1858</text>'
page(out("d_stygian"), "WHAT DISRAELI SAID", BG(), b)

# ======================= chapter 4 =======================
def thames_plan(new=False, east=False):
    s = f'<g filter="url(#sh)"><rect x="200" y="230" width="1520" height="700" rx="18" fill="url(#paper)" stroke="{K}" stroke-width="6"/></g>'
    s += river_band(640, 110, "#5a8ab0", 220, 1700)
    for k in range(7):
        x = 300 + k*200
        s += f'<line x1="{x}" y1="280" x2="{x + 20}" y2="{560 if new else 630}" stroke="#8a6a3a" stroke-width="12" stroke-linecap="round"/>'
        s += f'<line x1="{x + 30}" y1="900" x2="{x + 10}" y2="{820 if new else 760}" stroke="#8a6a3a" stroke-width="12" stroke-linecap="round"/>'
        if not new:
            s += f'<path d="M{x + 20} 630 q10 30 0 50" stroke="#6a5028" stroke-width="14" fill="none"/>'
    if new:
        s += f'<line x1="260" y1="575" x2="1640" y2="575" stroke="#b8283c" stroke-width="26" stroke-linecap="round"/>'
        s += f'<line x1="260" y1="815" x2="1640" y2="815" stroke="#b8283c" stroke-width="26" stroke-linecap="round"/>'
    if east:
        s += arrow(1350, 575, 1660, 575, "#ffd14a", 18, "awy") + arrow(1350, 815, 1660, 815, "#ffd14a", 18, "awy")
        s += label(1550, 520, "EAST", 60, "#ffd14a")
    return s
page(out("d_oldsewers"), "THE OLD SEWERS", BG(), thames_plan() + label(960, 990, "STRAIGHT DOWNHILL INTO THE THAMES", 48, "#ffd14a"))
page(out("d_interceptors"), "INTERCEPTING SEWERS", BG(), thames_plan(True) + label(960, 990, "NEW TUNNELS CATCH THE WASTE", 48, "#ff8a8a"))
page(out("d_east"), "AWAY FROM THE CENTRE", BG(), thames_plan(True, True) + label(960, 990, "CARRIED EAST, FAR FROM CENTRAL LONDON", 48, "#ffd14a"))

b = f'<path d="M200 860 L900 860 L900 760 L1720 760" fill="none" stroke="#8a7a5a" stroke-width="16"/>'
b += tunnel_section(450, 780, 70) + tunnel_section(1450, 680, 70)
b += f'<g filter="url(#sh)"><rect x="760" y="380" width="300" height="420" fill="url(#brick)" stroke="{K}" stroke-width="6"/><rect x="900" y="300" width="50" height="90" fill="#6a3a22" stroke="{K}" stroke-width="5"/>'
b += f'<line x1="790" y1="460" x2="1030" y2="430" stroke="{K}" stroke-width="14"/><circle cx="910" cy="445" r="16" fill="#ffd14a" stroke="{K}" stroke-width="4"/></g>'
b += '<ellipse cx="925" cy="270" rx="70" ry="36" fill="#cfcfcf" opacity="0.7" filter="url(#soft)"/>'
b += arrow(560, 800, 760, 800, "#c8a060", 14, "awb") + arrow(1060, 700, 1340, 690, "#c8a060", 14, "awb")
b += label(910, 900, "STEAM PUMP LIFTS IT UP", 50, "#ffd14a")
page(out("d_lift"), "WHERE THE LAND IS FLAT", BG(), b)

b = tunnel_section(560, 560, 200) + "".join(tunnel_section(1180 + (k % 4)*130, 430 + (k // 4)*150, 40) for k in range(8))
b += gold_plaque(560, 900, "ABOUT 82 MILES", 56) + gold_plaque(1380, 900, "ABOUT 1,100 MILES", 56)
b += label(560, 250, "GIANT SEWERS", 50) + label(1380, 300, "STREET SEWERS", 50)
page(out("d_miles"), "HOW BIG WAS IT?", BG(), b)

b = ""
for r in range(9):
    for c in range(14 - (r % 2)):
        x = 260 + c*100 + (50 if r % 2 else 0); y = 760 - r*48
        if abs(x - 960) < 560 - r*45:
            b += f'<rect x="{x}" y="{y}" width="94" height="42" rx="4" fill="url(#brick)" stroke="{K}" stroke-width="3"/>'
b += gold_plaque(960, 900, "ABOUT 318,000,000 BRICKS", 66)
page(out("d_bricks"), "AROUND 318 MILLION BRICKS", BG(), b)

b = f'<g filter="url(#sh)"><path d="M380 520 L660 440 L900 520 L900 820 L380 820 Z" fill="#b0b0a8" stroke="{K}" stroke-width="6"/></g>'
b += "".join(f'<path d="M{1100 + k*140} 380 q20 50 0 100" stroke="#7fc8ff" stroke-width="12" fill="none" stroke-linecap="round"/>' for k in range(4))
b += f'<rect x="1040" y="560" width="620" height="260" rx="14" fill="#9a9a92" stroke="{K}" stroke-width="6" filter="url(#sh)"/>'
b += f'<rect x="1040" y="740" width="620" height="80" fill="#5a8ab0" opacity="0.7"/>'
b += label(640, 900, "PORTLAND CEMENT", 52) + label(1350, 900, "HARDENS EVEN WHEN WET", 52, "#7fc8ff")
page(out("d_cement"), "A CLEVER NEW MATERIAL", BG(), b)

b = river_band(740, 260, x1=1240, x2=1920)
b += f'<g filter="url(#sh)"><path d="M120 360 L1240 360 L1240 1000 L120 1000 Z" fill="#c9b48a" stroke="{K}" stroke-width="6"/></g>'
b += f'<rect x="120" y="330" width="1120" height="40" fill="#4a4a4a" stroke="{K}" stroke-width="5"/>'
b += f'<g filter="url(#shs)"><rect x="400" y="270" width="140" height="60" rx="14" fill="#d1495b" stroke="{K}" stroke-width="4"/><circle cx="430" cy="335" r="16" fill="#222"/><circle cx="510" cy="335" r="16" fill="#222"/></g>'
b += f'<rect x="240" y="470" width="560" height="260" rx="30" fill="#3a3a44" stroke="{K}" stroke-width="6"/>'
b += f'<rect x="330" y="540" width="280" height="140" rx="20" fill="#4a7ab0" stroke="{K}" stroke-width="5"/>' + "".join(f'<rect x="{350 + k*80}" y="565" width="50" height="40" fill="#ffd98a"/>' for k in range(3))
b += tunnel_section(1000, 820, 100)
b += label(470, 245, "ROAD", 50, "#ffd14a") + label(520, 790, "RAILWAY", 50) + label(1000, 640, "SEWER", 50, "#ffd14a")
b += label(1600, 700, "THAMES", 50, "#7fc8ff")
page(out("d_embankment"), "THE VICTORIA EMBANKMENT", BG(), b)

# ======================= chapter 5 =======================
b = gold_plaque(960, 470, "1866", 140) + label(960, 700, "ALMOST 4,000 DEATHS", 84, "#ffffff") + label(960, 820, "IN LONDON'S EAST END", 60, "#ffd14a")
page(out("d_1866"), "CHOLERA STRIKES AGAIN", BG(), b)

b = london_map(260, 230, 1400, 680, lambda i, x, y: "#d1495b" if x > 1330 else "#7ac850")
b += label(780, 980, "CONNECTED: SAFE", 50, "#9adf5a") + label(1450, 980, "NOT YET CONNECTED", 50, "#ff8a8a")
page(out("d_connected"), "THE ONE GAP IN THE SYSTEM", BG(), b)

b = glass(560, 760, 380) + glass(1360, 760, 0.1 * 0 + 1, "none") if False else glass(560, 760, 380)
b += stink(1360, 560, 1.6)
b += plaque(560, 880, "DIRTY WATER: YES", 54, "url(#red3d)") + plaque(1360, 880, "BAD AIR: NO", 54, "url(#blue3d)")
page(out("d_water_not_air"), "SNOW WAS RIGHT", BG(), b)

b = nose(1300, 520, 1.6)
rr = random.Random(2)
for k in range(14):
    x, y = 300 + rr.random()*780, 300 + rr.random()*480
    b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="#9adf5a" stroke="{K}" stroke-width="4"/><circle cx="{x + 24:.0f}" cy="{y - 10:.0f}" r="14" fill="#cfe8a0" stroke="{K}" stroke-width="3"/>'
b += arrow(900, 560, 1200, 680, "#9adf5a", 12) + label(640, 880, "SMELL MOLECULES", 52, "#9adf5a") + label(1360, 940, "GROSS... BUT HARMLESS", 50)
page(out("d_smell"), "WHAT A SMELL REALLY IS", BG(), b)

b = f'<circle cx="900" cy="540" r="300" fill="#dfefff" fill-opacity="0.18" stroke="#c9d0d8" stroke-width="26" filter="url(#sh)"/>'
b += f'<line x1="1110" y1="760" x2="1380" y2="1000" stroke="#7a4a26" stroke-width="56" stroke-linecap="round"/>'
b += bacterium(860, 520, 1.6, -10) + bacterium(1000, 640, 0.9, 30) + bacterium(780, 680, 0.8, -40)
b += label(1500, 420, "CHOLERA", 64, "#9adf5a") + label(1500, 500, "BACTERIUM", 64, "#9adf5a") + label(1500, 600, "TOO SMALL TO SEE", 44)
page(out("d_bacterium"), "THE REAL KILLER", BG(), b)

b = stink(520, 500, 1.6) + label(520, 760, "WHAT THEY THOUGHT:", 50, "#cfe8a0") + label(520, 840, "THE SMELL KILLS", 62)
b += glass(1400, 700, 360) + bacterium(1400, 560, 0.6) + label(1400, 800, "WHAT REALLY KILLED:", 50, "#ffd14a") + label(1400, 880, "THE WATER", 62)
b += '<line x1="960" y1="260" x2="960" y2="900" stroke="#fff" stroke-opacity="0.3" stroke-width="4" stroke-dasharray="14 12"/>'
page(out("d_reason"), "RIGHT FIX, WRONG REASON", BG(), b)

b = gold_plaque(960, 500, "1866", 140) + label(960, 740, "LONDON'S LAST BIG", 72) + label(960, 840, "CHOLERA OUTBREAK", 72, "#9adf5a")
page(out("d_last"), "THE VERY LAST ONE", BG(), b)

# ======================= chapter 6 =======================
steps = ["YOUR TOILET", "STREET PIPE", "BIGGER SEWER", "INTERCEPTOR", "TREATMENT WORKS"]
b = ""
for k, t in enumerate(steps):
    x = 240 + k*360; r = 50 + k*18
    b += tunnel_section(x, 520, r, "url(#sewer)") if 0 < k < 4 else ""
    if k == 0: b += toilet(x, 640, 1.0)
    if k == 4: b += "".join(f'<circle cx="{x - 60 + j*120}" cy="{500}" r="70" fill="url(#clean)" stroke="{K}" stroke-width="6" filter="url(#shs)"/>' for j in range(2))
    b += label(x, 760, t, 38, "#ffd14a" if k in (3, 4) else "#fff")
    if k < 4: b += arrow(x + 110 + k*6, 520, x + 230, 520, "#c8a060", 12, "awb")
page(out("d_flushpath"), "WHERE YOUR FLUSH GOES", BG(), b)

b = "".join(f'<line x1="{x}" y1="230" x2="{x - 30}" y2="330" stroke="#7fc8ff" stroke-width="6" stroke-linecap="round"/>' for x in range(260, 1700, 90))
b += tunnel_section(760, 600, 160, "#6a5028")
b += f'<path d="M920 640 Q1100 640 1160 760" stroke="#6a5028" stroke-width="40" fill="none" stroke-linecap="round"/>'
b += river_band(780, 160, x1=1100, x2=1920) + label(760, 900, "TUNNELS FILL UP", 50) + label(1500, 1000 - 40, "OVERFLOW INTO THE RIVER", 50, "#ffd14a")
page(out("d_overflow"), "WHEN IT RAINS HARD", BG(), b)

b = river_band(560, 260, "#5a5a50") + gold_plaque(960, 400, "1957", 110) + label(960, 960, "\"BIOLOGICALLY DEAD\"", 72, "#ff8a8a")
b += f'<g transform="translate(960 690)"><path d="M-120 0 q60 -60 160 0 q-100 60 -160 0 Z M40 0 l50 -40 l0 80 Z" fill="#cfcfc8" stroke="{K}" stroke-width="5"/><path d="M-80 -16 l16 16 m0 -16 l-16 16" stroke="{K}" stroke-width="5"/></g>'
page(out("d_dead"), "THE RIVER IN 1957", BG(), b)

b = river_band(330, 140, "url(#clean)") + f'<rect x="0" y="470" width="1920" height="430" fill="#4a3a26"/>'
b += f'<rect x="120" y="610" width="1680" height="150" rx="75" fill="#2a2a30" stroke="#c9c9c9" stroke-width="12" filter="url(#sh)"/>'
b += gold_plaque(960, 960, "25 KM LONG, FINISHED IN 2025", 56)
b += label(960, 700, "THE THAMES TIDEWAY TUNNEL", 56, "#ffd14a")
page(out("d_tideway"), "LONDON'S SUPER SEWER", BG(), b)
print("cards written to", D)
