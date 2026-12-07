"""Byte reaction scenes for canned_story: Byte in a themed, illustrated set with props that show the line
(replaces the plain-background k_* composites and c039/c077). Files are b_<seg>.html -> b_<seg>.png, so the
card caption-hide in build_edit_long (d_* only) does not apply: the narration captions stay visible.
Only poses with a mouth are used (see cast/library/byte/poses.json "no_mouth")."""
import os, sys, random, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from cardkit import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards"); os.makedirs(D, exist_ok=True)
def out(cid): return os.path.join(D, cid + ".html")
FLOOR = 860


def soldier(cx, cy, s=1.0, slump=0.0, col="#2f4a8a"):
    """stickman soldier icon: round white head, dot eyes, small mouth, shako hat, blue coat"""
    r = 26 * s; hy = cy + slump * 18 * s; hx = cx + slump * 10 * s
    g = f'<g filter="url(#shs)"><path d="M{cx - 26*s:.0f} {cy + r + 8*s:.0f} L{cx + 26*s:.0f} {cy + r + 8*s:.0f} L{cx + 22*s:.0f} {cy + r + 70*s:.0f} L{cx - 22*s:.0f} {cy + r + 70*s:.0f} Z" fill="{col}" stroke="#24181c" stroke-width="{4*s:.1f}"/>'
    g += f'<path d="M{cx - 10*s:.0f} {cy + r + 70*s:.0f} L{cx - 14*s:.0f} {cy + r + 112*s:.0f} M{cx + 10*s:.0f} {cy + r + 70*s:.0f} L{cx + 14*s:.0f} {cy + r + 112*s:.0f}" stroke="#24181c" stroke-width="{6*s:.1f}" stroke-linecap="round"/>'
    g += f'<path d="M{cx - 24*s:.0f} {cy + r + 16*s:.0f} L{cx - 34*s:.0f} {cy + r + 60*s:.0f} M{cx + 24*s:.0f} {cy + r + 16*s:.0f} L{cx + 34*s:.0f} {cy + r + 60*s:.0f}" stroke="#24181c" stroke-width="{6*s:.1f}" stroke-linecap="round"/>'
    g += f'<path d="M{cx - 3*s:.0f} {cy + r + 10*s:.0f} L{cx - 3*s:.0f} {cy + r + 66*s:.0f}" stroke="#e8d6ad" stroke-width="{4*s:.1f}"/>'
    g += f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="{r:.0f}" fill="#fff" stroke="#24181c" stroke-width="{4*s:.1f}"/>'
    g += f'<rect x="{hx - 20*s:.0f}" y="{hy - r - 30*s:.0f}" width="{40*s:.0f}" height="{36*s:.0f}" rx="{4*s:.0f}" fill="#1c1c28" stroke="#24181c" stroke-width="{3*s:.1f}"/>'
    g += f'<rect x="{hx - 22*s:.0f}" y="{hy - r + 2*s:.0f}" width="{44*s:.0f}" height="{6*s:.0f}" fill="#d1495b"/>'
    g += f'<circle cx="{hx - 8*s:.0f}" cy="{hy + 2*s:.0f}" r="{3.5*s:.1f}" fill="#24181c"/><circle cx="{hx + 8*s:.0f}" cy="{hy + 2*s:.0f}" r="{3.5*s:.1f}" fill="#24181c"/>'
    mouth = f'M{hx - 7*s:.0f} {hy + 15*s:.0f} Q{hx:.0f} {hy + (8 if slump else 20)*s:.0f} {hx + 7*s:.0f} {hy + 15*s:.0f}'
    return g + f'<path d="{mouth}" stroke="#24181c" stroke-width="{3*s:.1f}" fill="none" stroke-linecap="round"/></g>'

def bg_dusk():
    return ('<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1d3d"/><stop offset="0.55" stop-color="#a8504a"/><stop offset="0.8" stop-color="#e89a5a"/></linearGradient>'
            '<rect width="1920" height="1080" fill="url(#dusk)"/><circle cx="1500" cy="560" r="120" fill="#ffd38a" opacity="0.8" filter="url(#glow)"/>'
            '<path d="M0 760 Q300 680 640 740 Q1000 800 1340 720 Q1660 660 1920 730 L1920 1080 L0 1080 Z" fill="#4a3428"/>'
            '<path d="M0 840 Q420 790 900 830 Q1400 870 1920 810 L1920 1080 L0 1080 Z" fill="#33231a"/>'
            '<rect width="1920" height="1080" filter="url(#woodf)" opacity="0.25"/>')


def floor(col="#5a3418"):
    return (f'<linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="#1e0f05"/></linearGradient>'
            f'<rect x="0" y="{FLOOR - 40}" width="1920" height="{1120 - FLOOR}" fill="url(#fl)"/><rect x="0" y="{FLOOR - 40}" width="1920" height="{1120 - FLOOR}" filter="url(#woodf)"/>'
            f'<rect x="0" y="{FLOOR - 40}" width="1920" height="5" fill="#f2c28a" fill-opacity="0.35"/>')


def qmark(x, y, s=1.0, col="#ffd36b", rot=0, ch="?"):
    return (f'<g transform="rotate({rot} {x} {y})" filter="url(#shs)"><text x="{x}" y="{y}" font-size="{150*s:.0f}" fill="{col}" text-anchor="middle" '
            f'stroke="#24181c" stroke-width="{8*s:.1f}" paint-order="stroke">{ch}</text></g>')


def crate(x, y, w, h):
    return (f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#woodh)" stroke="#24181c" stroke-width="6"/>'
            f'<path d="M{x} {y} L{x + w} {y + h} M{x + w} {y} L{x} {y + h}" stroke="#5a2e12" stroke-width="10"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#24181c" stroke-width="6"/></g>')


def pedestal(cx, top, w=260, h=200):
    return (f'<g filter="url(#sh)"><rect x="{cx - w/2}" y="{top}" width="{w}" height="{h}" fill="#e9dcc2" stroke="#24181c" stroke-width="6"/>'
            f'<rect x="{cx - w/2 - 20}" y="{top - 24}" width="{w + 40}" height="30" fill="#f6ecd6" stroke="#24181c" stroke-width="6"/>'
            f'<rect x="{cx - w/2 - 20}" y="{top + h - 6}" width="{w + 40}" height="30" fill="#d6c6a6" stroke="#24181c" stroke-width="6"/></g>')


def jar(cx, cy, s=1.0, fill="#d9822b"):
    w, h = 170 * s, 230 * s; x, y = cx - w / 2, cy - h / 2
    return (f'<g filter="url(#sh)"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{30*s:.0f}" fill="#cfe9ee" fill-opacity="0.55" stroke="#24181c" stroke-width="6"/>'
            f'<rect x="{x + 10*s:.0f}" y="{y + h*0.35:.0f}" width="{w - 20*s:.0f}" height="{h*0.6:.0f}" rx="{22*s:.0f}" fill="{fill}"/>'
            + "".join(f'<circle cx="{x + w*(0.25 + 0.22*k):.0f}" cy="{y + h*(0.55 + 0.12*(k % 2)):.0f}" r="{14*s:.0f}" fill="#f2b04a" stroke="#8a4a12" stroke-width="3"/>' for k in range(3))
            + f'<rect x="{x + 22*s:.0f}" y="{y + 14*s:.0f}" width="{14*s:.0f}" height="{h*0.8:.0f}" rx="6" fill="#fff" opacity="0.5"/>'
            f'<rect x="{cx - 50*s:.0f}" y="{y - 40*s:.0f}" width="{100*s:.0f}" height="{48*s:.0f}" rx="8" fill="#c9a36a" stroke="#24181c" stroke-width="6"/>'
            f'<path d="M{x:.0f} {y + 6*s:.0f} L{x + w:.0f} {y + 6*s:.0f}" stroke="#24181c" stroke-width="5"/>'
            f'<path d="M{cx - 60*s:.0f} {y - 10*s:.0f} L{cx + 60*s:.0f} {y + 2*s:.0f}" stroke="#7a7f86" stroke-width="{8*s:.0f}" stroke-linecap="round"/></g>')


def padlock(cx, cy, s=1.0):
    return (f'<g filter="url(#sh)"><path d="M{cx - 40*s:.0f} {cy} L{cx - 40*s:.0f} {cy - 40*s:.0f} A{40*s:.0f} {40*s:.0f} 0 0 1 {cx + 40*s:.0f} {cy - 40*s:.0f} L{cx + 40*s:.0f} {cy}" fill="none" stroke="url(#steel)" stroke-width="{18*s:.0f}"/>'
            f'<path d="M{cx - 40*s:.0f} {cy} L{cx - 40*s:.0f} {cy - 40*s:.0f} A{40*s:.0f} {40*s:.0f} 0 0 1 {cx + 40*s:.0f} {cy - 40*s:.0f} L{cx + 40*s:.0f} {cy}" fill="none" stroke="#24181c" stroke-width="4"/>'
            f'<rect x="{cx - 66*s:.0f}" y="{cy - 6*s:.0f}" width="{132*s:.0f}" height="{110*s:.0f}" rx="{14*s:.0f}" fill="url(#gold)" stroke="#24181c" stroke-width="6"/>'
            f'<circle cx="{cx}" cy="{cy + 38*s:.0f}" r="{13*s:.0f}" fill="#24181c"/><rect x="{cx - 6*s:.0f}" y="{cy + 40*s:.0f}" width="{12*s:.0f}" height="{36*s:.0f}" fill="#24181c"/></g>')


def chain(x0, y0, x1, y1, n=9):
    return "".join(f'<ellipse cx="{x0 + (x1 - x0) * k / n:.0f}" cy="{y0 + (y1 - y0) * k / n:.0f}" rx="22" ry="13" fill="none" stroke="url(#steel)" stroke-width="9" transform="rotate({math.degrees(math.atan2(y1 - y0, x1 - x0)) + (90 if k % 2 else 0):.0f} {x0 + (x1 - x0) * k / n:.0f} {y0 + (y1 - y0) * k / n:.0f})"/>' for k in range(n + 1))


def boot(cx, cy, s=1.0):
    return (f'<g transform="translate({cx} {cy}) scale({s})" filter="url(#sh)">'
            '<path d="M-70 -150 L30 -150 L36 -30 Q120 -20 150 20 Q158 50 120 52 L-80 52 Q-92 0 -78 -40 Z" fill="#5a3418" stroke="#24181c" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-84 40 L146 40" stroke="#24181c" stroke-width="7"/><path d="M-80 52 L120 52 L120 64 L-80 64 Z" fill="#2a1608" stroke="#24181c" stroke-width="5"/>'
            '<path d="M-60 -130 L20 -130 M-60 -100 L22 -100 M-60 -70 L24 -70" stroke="#c98b52" stroke-width="5" stroke-dasharray="10 10"/>'
            '<path d="M-58 -140 Q-50 -60 -40 20" stroke="#fff" stroke-opacity="0.25" stroke-width="12" fill="none" stroke-linecap="round"/></g>')


def plate(cx, cy, rx=260):
    return (f'<g filter="url(#sh)"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*0.28:.0f}" fill="#f4f1ea" stroke="#24181c" stroke-width="6"/>'
            f'<ellipse cx="{cx}" cy="{cy - 4}" rx="{rx*0.72:.0f}" ry="{rx*0.19:.0f}" fill="none" stroke="#c9c2b2" stroke-width="5"/></g>')


def fork_knife(cx, cy):
    return (f'<g filter="url(#shs)"><rect x="{cx - 330}" y="{cy - 110}" width="14" height="200" rx="7" fill="url(#steel)" stroke="#24181c" stroke-width="3"/>'
            + "".join(f'<rect x="{cx - 342 + k*12}" y="{cy - 160}" width="6" height="60" fill="url(#steel)" stroke="#24181c" stroke-width="2"/>' for k in range(4))
            + f'<path d="M{cx + 310} {cy - 170} Q{cx + 346} {cy - 120} {cx + 330} {cy - 40} L{cx + 330} {cy + 90} L{cx + 316} {cy + 90} L{cx + 316} {cy - 170} Z" fill="url(#steel)" stroke="#24181c" stroke-width="3"/></g>')


def hammer(x, y, s=1.0, rot=-25):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" filter="url(#sh)"><rect x="-14" y="-10" width="28" height="220" rx="12" fill="url(#woodh)" stroke="#24181c" stroke-width="5"/>'
            '<path d="M-70 -50 L60 -50 L80 -30 L80 0 L-70 0 Z" fill="url(#steel)" stroke="#24181c" stroke-width="5" stroke-linejoin="round"/></g>')


def chisel(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" filter="url(#sh)"><rect x="-16" y="-10" width="32" height="120" rx="10" fill="url(#woodh)" stroke="#24181c" stroke-width="5"/>'
            '<path d="M-10 -10 L-10 -150 L0 -170 L10 -150 L10 -10 Z" fill="url(#steel)" stroke="#24181c" stroke-width="5" stroke-linejoin="round"/></g>')


def bayonet(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" filter="url(#sh)"><path d="M-9 -260 L0 -300 L9 -260 L9 0 L-9 0 Z" fill="url(#steel)" stroke="#24181c" stroke-width="5" stroke-linejoin="round"/>'
            '<rect x="-36" y="0" width="72" height="16" rx="6" fill="#6a7076" stroke="#24181c" stroke-width="4"/><rect x="-12" y="16" width="24" height="70" rx="8" fill="#6a7076" stroke="#24181c" stroke-width="4"/></g>')


def dented_can(cx, cy, s=1.0):
    return (can3d(cx, cy, s) + f'<path d="M{cx - 30*s:.0f} {cy - 110*s:.0f} l18 26 l14 -20 l16 24" stroke="#24181c" stroke-width="5" fill="none"/>'
            f'<path d="M{cx + 20*s:.0f} {cy - 40*s:.0f} q20 10 6 30" stroke="#4a525a" stroke-width="5" fill="none"/>')


def shelf(y, x0=60, x1=1100):
    return (f'<g filter="url(#sh)"><rect x="{x0}" y="{y}" width="{x1 - x0}" height="26" fill="url(#woodh)" stroke="#24181c" stroke-width="5"/>'
            f'<path d="M{x0 + 40} {y + 26} L{x0 + 70} {y + 80} M{x1 - 40} {y + 26} L{x1 - 70} {y + 80}" stroke="#4a2410" stroke-width="12"/></g>')


def ship_window():
    return ('<g filter="url(#sh)"><circle cx="1560" cy="380" r="170" fill="#9cc7dc" stroke="#6a4a2a" stroke-width="40"/>'
            '<circle cx="1560" cy="380" r="170" fill="none" stroke="#24181c" stroke-width="6"/>'
            '<path d="M1400 440 Q1480 400 1560 440 Q1640 480 1720 440 L1720 560 L1400 560 Z" fill="#2d5878" clip-path="circle(170px at 1560px 380px)"/></g>')


B = lambda pose, x, h=600, flip=False: byte(pose, x, FLOOR + 40, h, flip)

# g005 "Wait. Tin cans? Killers?"
b = bg_velvet("#4a1420", "#12060a") + floor("#3a1e10")
b += '<ellipse cx="620" cy="600" rx="420" ry="300" fill="#ff3b3b" opacity="0.18" filter="url(#glow)"/>'
b += crate(380, 640, 480, 230) + can3d(500, 530, 0.95) + can3d(740, 530, 0.95) + can3d(620, 470, 1.05)
b += qmark(470, 330, 1.0, "#ff5a5a", -12) + qmark(780, 300, 1.2, "#ff5a5a", 10, "!") + qmark(640, 250, 0.8, "#ffd36b", 0)
b += B("10_shocked_with_both_hands", 1380, 640)
page(out("b_005"), "", "", b)

# g010 "Let's find out."
b = bg_wood_wall("#6a3e1e", "#3a2010") + floor()
b += '<ellipse cx="700" cy="420" rx="300" ry="380" fill="#fff2c0" opacity="0.25" filter="url(#glow)"/>'
b += pedestal(700, 640, 280, 220) + can3d(700, 520, 1.25)
b += ('<g filter="url(#sh)" transform="translate(930 360) rotate(-30)"><circle cx="0" cy="0" r="95" fill="#cfe9ee" fill-opacity="0.35" stroke="url(#gold)" stroke-width="22"/>'
      '<circle cx="0" cy="0" r="95" fill="none" stroke="#24181c" stroke-width="5"/><rect x="-16" y="105" width="32" height="170" rx="12" fill="url(#woodh)" stroke="#24181c" stroke-width="5"/>'
      '<path d="M-50 -40 Q-30 -70 10 -72" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.8"/></g>')
for x, y, s in ((560, 300, 0.9), (840, 560, 0.6), (600, 640, 0.5)): b += sparkle(x, y, s)
b += B("20_having_an_idea_with", 1360)
page(out("b_010"), "", "", b)

# g012 "an army marches on its stomach. If the food goes bad, the army stops."
b = bg_dusk()
for k in range(9):
    x = 140 + k * 115; b += soldier(x, 590 + (k % 2) * 14, 1.25)
b += ('<g filter="url(#sh)"><path d="M150 360 Q560 300 1060 360 L1060 450 Q560 390 150 450 Z" fill="url(#red3d)" stroke="#24181c" stroke-width="6"/>'
      '<text x="605" y="425" font-size="50" fill="#fff" text-anchor="middle" stroke="#24181c" stroke-width="5" paint-order="stroke">AN ARMY MARCHES ON ITS STOMACH</text></g>')
b += B("04_pointing_straight_up", 1460, 620)
page(out("b_012"), "", "", b)

# g029 "And here's the twist. Appert had no idea why it worked."
b = bg_lab() + floor("#2a3a40")
b += '<ellipse cx="640" cy="560" rx="300" ry="300" fill="#7ff0ff" opacity="0.2" filter="url(#glow)"/>'
b += jar(640, 640, 1.35)
for x, y, s, r in ((420, 360, 0.9, -15), (880, 320, 1.1, 12), (650, 250, 0.7, 0), (1600, 330, 0.8, 15)): b += qmark(x, y, s, "#7ff0ff", r)
b += B("14_confused", 1330)
page(out("b_029"), "", "", b)

# g038 "There was just one problem."
b = bg_wood_wall() + floor()
b += crate(420, 650, 420, 220) + can3d(630, 520, 1.3)
b += chain(470, 470, 800, 600, 10) + chain(470, 600, 800, 470, 10) + padlock(630, 560, 0.8)
b += plaque(630, 290, "1 PROBLEM", 58)
b += B("05_counting_on_fingers", 1330)
page(out("b_038"), "", "", b)

# g040 "How do you open it?"
b = bg_wood_wall("#5a6a7a", "#2a3440") + floor("#4a3020")
b += ship_window()
b += crate(330, 660, 520, 210) + can3d(590, 500, 1.6)
for x, y, s, r in ((380, 300, 1.0, -14), (820, 280, 1.2, 12)): b += qmark(x, y, s, "#ffd36b", r)
b += B("06_open_palm_shrug", 1180)
page(out("b_040"), "", "", b)

# g049 "Back home, people called him: the man who ate his boots."
b = bg_wood_wall("#5a3a24", "#2a1608") + table(760, "#7a4a26")
b += plate(700, 760, 300) + boot(690, 690, 1.15) + fork_knife(700, 760)
b += B("18_facepalm_with_one_hand", 1480, 640)
b += plaque(760, 330, "THE MAN WHO ATE HIS BOOTS", 52)
page(out("b_049"), "", "", b)

# g061 "So... did the cans kill them?"
b = bg_ice() + ('<path d="M0 760 Q400 700 900 760 Q1400 820 1920 740 L1920 1080 L0 1080 Z" fill="#e8f4fa"/>'
                '<path d="M0 860 Q500 820 1000 870 Q1500 910 1920 850 L1920 1080 L0 1080 Z" fill="#c9e2ee"/>')
b += '<ellipse cx="640" cy="560" rx="300" ry="260" fill="#fff" opacity="0.15" filter="url(#glow)"/>'
b += dented_can(640, 640, 1.4) + qmark(640, 330, 1.4, "#ff5a5a", 0)
b += B("11_scared", 1340)
page(out("b_061"), "", "", b)

# g067 "...the easiest way to open your dinner was a hammer, a chisel... or a weapon."
b = bg_wood_wall() + table(780, "#7a4a26")
b += dented_can(760, 690, 1.25) + chisel(420, 760, 1.1, -70) + bayonet(1000, 800, 1.0, 72) + hammer(300, 640, 1.0, -30)
b += B("38_hammering_with_a_hammer", 1500, 620)
page(out("b_067"), "", "", b)

# g078 "Fifty years of struggle... for a little tin can."
b = bg_velvet("#22314a", "#0b111c") + floor("#3a2a20")
b += '<ellipse cx="760" cy="560" rx="260" ry="320" fill="#fff6d8" opacity="0.3" filter="url(#glow)"/>'
b += pedestal(760, 640, 300, 220) + can3d(760, 560, 0.75)
for x, y, s in ((640, 440, 0.9), (900, 470, 0.7), (780, 380, 0.6)): b += sparkle(x, y, s)
b += gold_plaque(760, 300, "50 YEARS", 64)
b += B("06_open_palm_shrug", 1400)
page(out("b_078"), "", "", b)

# g079 "The can didn't just feed armies. It fed explorers, cities... and probably you, this week."
b = bg_wood_wall("#7a5030", "#4a2a14") + floor()
r = random.Random(4)
for y in (300, 560):
    b += shelf(y + 120)
    for k in range(6):
        b += can3d(150 + k * 165, y + 50, 0.62 + r.uniform(-0.04, 0.04))
b += B("08_very_happy_with_a", 1450)
page(out("b_079"), "", "", b)

# g080 "Which everyday thing should we crack open next? Tell us in the comments, and subscribe..."
b = bg_velvet() + floor("#3a1e10")
b += crate(420, 560, 420, 320) + qmark(630, 520, 1.6, "#ffd36b", 0)
for x, y, s in ((420, 440, 0.9), (860, 470, 0.8), (640, 280, 0.7)): b += sparkle(x, y, s)
b += plaque(1060, 330, "WHAT'S NEXT?", 62)
b += B("32_thumbs_up", 1500, 620)
page(out("b_080"), "", "", b)
