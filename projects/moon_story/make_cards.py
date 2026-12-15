"""Moon what-if diagram cards (D: shots). Writes cards/<id>.html; render with pipeline/render_cards.py projects/moon_story.
Space look: deep-blue starfield with nebula glow, glossy Earth/Moon/Sun. Keep the bottom ~200 px calm for captions."""
import os, sys, random, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from cardkit import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards"); os.makedirs(D, exist_ok=True)
def out(cid): return os.path.join(D, cid + ".html")
K = "#1b1420"

GRADS = '''<defs>
<radialGradient id="earthg" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#7fd0ff"/><stop offset="0.55" stop-color="#2a78c8"/><stop offset="1" stop-color="#0d2f66"/></radialGradient>
<radialGradient id="moong" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="#c9ccd6"/><stop offset="1" stop-color="#7d8291"/></radialGradient>
<radialGradient id="sung" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stop-color="#fffbe0"/><stop offset="0.5" stop-color="#ffd14a"/><stop offset="1" stop-color="#f08a1c"/></radialGradient>
<radialGradient id="marsg" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffb08a"/><stop offset="0.6" stop-color="#d0562c"/><stop offset="1" stop-color="#6e2414"/></radialGradient>
<radialGradient id="neb1" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#7a4cc4" stop-opacity="0.45"/><stop offset="1" stop-color="#7a4cc4" stop-opacity="0"/></radialGradient>
<radialGradient id="neb2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#2aa0c8" stop-opacity="0.35"/><stop offset="1" stop-color="#2aa0c8" stop-opacity="0"/></radialGradient>
<linearGradient id="bar1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1ff"/><stop offset="1" stop-color="#8a90a8"/></linearGradient>
<linearGradient id="bar2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe58a"/><stop offset="1" stop-color="#e08a1c"/></linearGradient>
<marker id="aw" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#fff"/></marker>
</defs>'''


def bg_space(seed=1):
    r = random.Random(seed)
    s = GRADS + '<rect width="1920" height="1080" fill="#0b1030"/>'
    s += '<rect width="1920" height="1080" fill="url(#spot)" opacity="0.15"/>'
    s += f'<ellipse cx="{r.randint(300,800)}" cy="{r.randint(250,600)}" rx="700" ry="380" fill="url(#neb1)"/>'
    s += f'<ellipse cx="{r.randint(1100,1700)}" cy="{r.randint(400,800)}" rx="760" ry="420" fill="url(#neb2)"/>'
    for _ in range(260):
        x, y, rr = r.random() * 1920, r.random() * 1080, r.choice((1.2, 1.6, 2.2, 3))
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr}" fill="#fff" opacity="{r.uniform(0.35, 1):.2f}"/>'
    for _ in range(10):
        s += sparkle(r.random() * 1920, r.random() * 800, r.uniform(0.4, 0.8))
    return s


def earth(cx, cy, r, tilt=0, axis=False, bulge=0):
    rx, ry = r * (1 + bulge), r
    s = f'<g filter="url(#sh)" transform="rotate({tilt} {cx} {cy})">'
    if axis:
        s += f'<line x1="{cx}" y1="{cy - r*1.45}" x2="{cx}" y2="{cy + r*1.45}" stroke="#fff" stroke-width="7" stroke-dasharray="18 12"/>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#earthg)" stroke="{K}" stroke-width="6"/>'
    # simple continents
    for dx, dy, w, h, a in ((-0.35, -0.25, 0.35, 0.22, 20), (0.2, 0.05, 0.3, 0.38, -15), (-0.25, 0.35, 0.22, 0.16, 5), (0.35, -0.45, 0.2, 0.1, 0)):
        s += f'<ellipse cx="{cx + dx*r:.0f}" cy="{cy + dy*r:.0f}" rx="{w*r:.0f}" ry="{h*r:.0f}" transform="rotate({a} {cx + dx*r:.0f} {cy + dy*r:.0f})" fill="#5cbf6a" stroke="#2d6b36" stroke-width="3"/>'
    s += f'<ellipse cx="{cx - r*0.3:.0f}" cy="{cy - r*0.45:.0f}" rx="{r*0.45:.0f}" ry="{r*0.2:.0f}" fill="url(#gloss)" opacity="0.7"/>'
    if axis:
        s += f'<line x1="{cx}" y1="{cy - r*1.45}" x2="{cx}" y2="{cy - r}" stroke="#fff" stroke-width="7"/>'
    return s + '</g>'


def moon(cx, cy, r):
    s = f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#moong)" stroke="{K}" stroke-width="5"/>'
    for dx, dy, cr in ((-0.3, -0.2, 0.18), (0.25, 0.1, 0.14), (-0.05, 0.4, 0.1), (0.35, -0.35, 0.08)):
        s += f'<circle cx="{cx + dx*r:.0f}" cy="{cy + dy*r:.0f}" r="{cr*r:.0f}" fill="#a3a8b6" stroke="#7d8291" stroke-width="2"/>'
    return s + '</g>'


def sun(cx, cy, r):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r*1.6}" fill="#ffd14a" opacity="0.35" filter="url(#glow)"/>'
    for k in range(16):
        a = k * math.pi / 8
        s += f'<line x1="{cx + math.cos(a)*r*1.1:.0f}" y1="{cy + math.sin(a)*r*1.1:.0f}" x2="{cx + math.cos(a)*r*1.4:.0f}" y2="{cy + math.sin(a)*r*1.4:.0f}" stroke="#ffd14a" stroke-width="10" stroke-linecap="round"/>'
    return s + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sung)" stroke="#a8520c" stroke-width="5"/>'


def arrow(x1, y1, x2, y2, col="#fff", w=8, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#aw)"{d}/>'


def label(x, y, txt, size=46, col="#fff", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" stroke="{K}" stroke-width="6" paint-order="stroke">{txt}</text>'


def icon_circle(cx, cy, r, inner, col="#2b3a7a"):
    return f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="#fff" stroke-width="6"/>{inner}</g>'


WAVE = lambda cx, cy: f'<path d="M{cx-60} {cy+10} q30 -40 60 0 t60 0" stroke="#7fd0ff" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M{cx-60} {cy+40} q30 -40 60 0 t60 0" stroke="#7fd0ff" stroke-width="12" fill="none" stroke-linecap="round"/>'
CAL = lambda cx, cy: (f'<rect x="{cx-50}" y="{cy-45}" width="100" height="95" rx="10" fill="#fff" stroke="{K}" stroke-width="5"/>'
                      f'<rect x="{cx-50}" y="{cy-45}" width="100" height="26" rx="8" fill="#d1495b"/>'
                      + "".join(f'<rect x="{cx-38+i*26}" y="{cy-8+j*22}" width="16" height="14" fill="#c9ccd6"/>' for i in range(3) for j in range(2)))
BEETLE = lambda cx, cy: (f'<circle cx="{cx+30}" cy="{cy+10}" r="34" fill="#8a5a2c" stroke="{K}" stroke-width="4"/>'
                         f'<ellipse cx="{cx-30}" cy="{cy+5}" rx="32" ry="24" fill="#2a2a3a" stroke="#9aa" stroke-width="3"/>'
                         f'<path d="M{cx-50} {cy+22} l-12 18 M{cx-30} {cy+26} l-4 20 M{cx-10} {cy+22} l10 18" stroke="#2a2a3a" stroke-width="6"/>')
TILT = lambda cx, cy: earth(cx, cy, 48, 23, True)
LION = lambda cx, cy: ("".join(f'<path d="M{cx} {cy} L{cx + 70*math.cos(k*math.pi/7):.0f} {cy + 70*math.sin(k*math.pi/7):.0f} L{cx + 70*math.cos((k+1)*math.pi/7):.0f} {cy + 70*math.sin((k+1)*math.pi/7):.0f} Z" fill="#8a4a14"/>' for k in range(0, 14, 1))
                       + f'<circle cx="{cx}" cy="{cy}" r="56" fill="#b8621a" stroke="{K}" stroke-width="4"/>'
                       + f'<circle cx="{cx-28}" cy="{cy-30}" r="12" fill="#f2b54a" stroke="{K}" stroke-width="3"/><circle cx="{cx+28}" cy="{cy-30}" r="12" fill="#f2b54a" stroke="{K}" stroke-width="3"/>'
                       f'<circle cx="{cx}" cy="{cy+4}" r="36" fill="#f2b54a" stroke="{K}" stroke-width="4"/>'
                       f'<circle cx="{cx-13}" cy="{cy-2}" r="5" fill="{K}"/><circle cx="{cx+13}" cy="{cy-2}" r="5" fill="{K}"/>'
                       f'<path d="M{cx-7} {cy+10} l7 7 l7 -7 z" fill="{K}"/><path d="M{cx-10} {cy+22} q10 8 20 0" stroke="{K}" stroke-width="4" fill="none"/>')

# 4 d_strings: the Moon quietly holds your world together
b = earth(480, 600, 250) + moon(1180, 560, 120)
for (x, y, inner) in ((1500, 330, WAVE(1500, 310)), (1700, 600, CAL(1700, 600)), (1500, 860, f'<g transform="translate(1500 860) scale(1.1) translate(-1500 -860)">{LION(1500, 860)}</g>'), (1050, 900, TILT(1050, 900))):
    b += f'<line x1="1180" y1="560" x2="{x}" y2="{y}" stroke="#fff" stroke-width="3" stroke-dasharray="6 8" opacity="0.8"/>'
    b += icon_circle(x, y, 95, inner)
page(out("d_strings"), "THE MOON'S QUIET JOBS", bg_space(4), b)

# 5 d_timeline
b = '<line x1="180" y1="560" x2="1760" y2="560" stroke="#fff" stroke-width="14" stroke-linecap="round" marker-end="url(#aw)"/>'
for k, (x, t, inner) in enumerate(((300, "TONIGHT", moon(300, 430, 70)), (720, "NEXT WEEK", WAVE(720, 420)), (1140, "YEARS", LION(1140, 420)), (1560, "10,000+ YEARS", TILT(1560, 420)))):
    b += f'<circle cx="{x}" cy="560" r="26" fill="#ffd14a" stroke="{K}" stroke-width="6"/>' + inner + label(x, 680, t, 52)
b += f'<line x1="232" y1="388" x2="368" y2="472" stroke="#d1495b" stroke-width="14" stroke-linecap="round"/>'
page(out("d_timeline"), "WHAT CHANGES, AND WHEN?", bg_space(5), b)

# 6 d_teaser
b = icon_circle(460, 520, 200, f'<g transform="translate(460 520) scale(2.2) translate(-460 -520)">{LION(460, 520)}</g>', "#1a2350")
b += icon_circle(960, 520, 200, f'<g transform="translate(960 520) scale(2.4) translate(-960 -520)">{BEETLE(960, 520)}</g>', "#1a2350")
b += icon_circle(1460, 520, 200, TILT(1460, 520).replace('r="48"', 'r="48"') and earth(1460, 520, 120, 35, True), "#1a2350")
b += '<path d="M1290 330 q170 -70 340 0" stroke="#ffd14a" stroke-width="8" fill="none" marker-end="url(#aw)"/>'
page(out("d_teaser"), "COMING UP", bg_space(6), b)

# 9 d_bounce: moonlight is reflected sunlight
b = sun(260, 460, 170) + moon(1100, 330, 110) + earth(1600, 760, 150)
for dy in (-40, 0, 40):
    b += arrow(450, 460 + dy, 980, 330 + dy * 0.6, "#ffe27a", 10)
for dx in (-30, 0, 30):
    b += arrow(1180 + dx, 420, 1500 + dx, 650, "#cfd6ff", 6, "16 12")
b += gold_plaque(1120, 640, "ABOUT 400,000x DIMMER", 52)
page(out("d_bounce"), "MOONLIGHT = SUNLIGHT", bg_space(9), b)

# 17 d_eclipse
b = sun(240, 500, 170) + moon(900, 500, 70) + earth(1560, 500, 220)
b += '<path d="M900 430 L1400 470 L1400 530 L900 570 Z" fill="#000" opacity="0.55"/>'
b += '<ellipse cx="1400" cy="500" rx="26" ry="34" fill="#000" opacity="0.8"/>'
b += '<path d="M820 420 L980 580 M980 420 L820 580" stroke="#d1495b" stroke-width="22" stroke-linecap="round"/>'
b += label(900, 680, "NO MOON = NO SHADOW", 56, "#ffe27a")
page(out("d_eclipse"), "HOW AN ECLIPSE WORKS", bg_space(17), b)

# 19 d_bulge
b = '<ellipse cx="760" cy="560" rx="400" ry="290" fill="#4fb3ff" opacity="0.45" stroke="#7fd0ff" stroke-width="6" stroke-dasharray="20 12"/>'
b += earth(760, 560, 250) + moon(1600, 560, 110)
b += arrow(1480, 560, 1200, 560, "#ffe27a", 12)
b += label(760, 930, "THE OCEANS STRETCH TOWARD THE MOON", 50)
page(out("d_bulge"), "WHERE TIDES COME FROM", bg_space(19), b)

# 20 d_tide_bars
b = moon(560, 260, 90) + sun(1360, 260, 80)
b += '<rect x="440" y="400" width="240" height="480" rx="20" fill="url(#bar1)" stroke="#fff" stroke-width="6" filter="url(#sh)"/>'
b += '<rect x="1240" y="660" width="240" height="220" rx="20" fill="url(#bar2)" stroke="#fff" stroke-width="6" filter="url(#sh)"/>'
b += label(560, 960, "MOON", 60) + label(1360, 960, "SUN: LESS THAN HALF", 60, "#ffe27a")
page(out("d_tide_bars"), "WHO PULLS THE TIDES?", bg_space(20), b)

# 37 d_lions: attacks before vs after full moon
phases = [0.0, 0.25, 0.5, 0.75, 1.0, 0.75, 0.5, 0.25, 0.0]
b = ""
for k, f in enumerate(phases):
    x = 260 + k * 175
    b += f'<circle cx="{x}" cy="330" r="60" fill="#2a2f4a" stroke="#fff" stroke-width="4"/>'
    b += f'<ellipse cx="{x}" cy="330" rx="{60*f:.0f}" ry="60" fill="url(#moong)"/>'
b += f'<g transform="translate(960 330)"><circle r="76" fill="none" stroke="#ffd14a" stroke-width="8"/></g>'
b += '<rect x="250" y="560" width="560" height="120" rx="20" fill="#4d5a8a" stroke="#fff" stroke-width="5" filter="url(#sh)"/>'
b += '<rect x="1110" y="460" width="560" height="320" rx="20" fill="#d1495b" stroke="#fff" stroke-width="5" filter="url(#sh)"/>'
b += label(530, 640, "BEFORE", 54) + label(1390, 640, "AFTER: 2-4x MORE", 54)
b += LION(1390, 880) + LION(530, 860)
page(out("d_lions"), "LION ATTACKS AND THE MOON", bg_space(37), b)

# 41 d_month
b = moon(520, 540, 190)
b += '<text x="1100" y="430" font-size="170" fill="#cfd6ff" text-anchor="middle" stroke="#1b1420" stroke-width="10" paint-order="stroke">MOON</text>'
b += arrow(1100, 500, 1100, 640, "#ffe27a", 14)
b += '<text x="1100" y="830" font-size="170" fill="#ffe27a" text-anchor="middle" stroke="#1b1420" stroke-width="10" paint-order="stroke">MONTH</text>'
page(out("d_month"), "WHERE 'MONTH' COMES FROM", bg_space(41), b)

# 42 d_calendar: festivals set by the Moon
b = moon(960, 540, 150)
icons = [(420, 330, f'<path d="M400 300 a40 40 0 1 0 40 60 a32 32 0 1 1 -40 -60" fill="#ffe27a"/><rect x="455" y="320" width="34" height="48" rx="6" fill="#ffd14a" stroke="{K}" stroke-width="4"/>', "RAMADAN"),
         (1500, 330, f'<ellipse cx="1500" cy="330" rx="56" ry="46" fill="#d1495b" stroke="{K}" stroke-width="5"/><rect x="1480" y="270" width="40" height="16" fill="#ffd14a"/><line x1="1500" y1="376" x2="1500" y2="404" stroke="#ffd14a" stroke-width="6"/>', "CHINESE NEW YEAR"),
         (420, 760, f'<ellipse cx="420" cy="760" rx="46" ry="60" fill="#8fd18a" stroke="{K}" stroke-width="5"/><path d="M378 750 q21 -16 42 0 t42 0" stroke="#d1495b" stroke-width="8" fill="none"/>', "EASTER"),
         (1500, 760, f'<path d="M1440 770 q60 50 120 0 z" fill="#c8741c" stroke="{K}" stroke-width="5"/><path d="M1500 760 q-14 -26 0 -50 q14 24 0 50" fill="#ffd14a"/>', "DIWALI")]
for x, y, inner, name in icons:
    b += f'<line x1="960" y1="540" x2="{x}" y2="{y}" stroke="#fff" stroke-width="3" stroke-dasharray="6 8" opacity="0.7"/>'
    b += icon_circle(x, y, 110, inner) + label(x, y + 160, name, 42)
page(out("d_calendar"), "SET BY THE MOON", bg_space(42), b)

# 45 d_tilt
b = sun(250, 540, 120) + earth(1080, 560, 260, 23.4, True)
b += '<line x1="1080" y1="160" x2="1080" y2="960" stroke="#ffe27a" stroke-width="5" stroke-dasharray="10 10"/>'
b += '<path d="M1080 250 A310 310 0 0 1 1203 275" stroke="#ffe27a" stroke-width="8" fill="none"/>'
b += label(1300, 230, "23.4°", 70, "#ffe27a")
page(out("d_tilt"), "EARTH IS TILTED", bg_space(45), b)

# 46 d_seasons
b = sun(960, 540, 130)
b += '<ellipse cx="960" cy="540" rx="720" ry="230" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="14 12" opacity="0.6"/>'
b += earth(330, 540, 130, 23.4, True) + earth(1590, 540, 130, 23.4, True)
b += label(330, 790, "SUMMER (NORTH)", 46, "#ffe27a") + label(1590, 790, "WINTER (NORTH)", 46, "#9fd8ff")
page(out("d_seasons"), "WHY WE HAVE SEASONS", bg_space(46), b)

# 48 d_precess: the Moon steadies the axis like a spinning top
b = '<ellipse cx="900" cy="230" rx="170" ry="46" fill="none" stroke="#ffe27a" stroke-width="7" stroke-dasharray="16 10"/>'
b += earth(900, 560, 240, 15, True, bulge=0.12) + moon(1560, 640, 90)
b += arrow(1460, 640, 1160, 600, "#cfd6ff", 10)
b += f'<circle cx="300" cy="300" r="60" fill="#d9a06a" stroke="{K}" stroke-width="5"/>' + label(300, 420, "JUPITER", 40)
b += arrow(360, 330, 560, 420, "#ff8a8a", 8, "14 10") + '<path d="M560 420 l40 -50" stroke="#ff8a8a" stroke-width="8" stroke-linecap="round"/>'
b += label(900, 960, "A STEADY, SLOW CIRCLE", 52)
page(out("d_precess"), "THE MOON STEADIES THE SPIN", bg_space(48), b)

# 49 d_rock
b = earth(960, 600, 220, 0)
for ang, col in ((-22.1, "#9fd8ff"), (-24.5, "#ffe27a")):
    a = math.radians(ang)
    b += f'<line x1="{960 + math.sin(a)*330:.0f}" y1="{600 - math.cos(a)*330:.0f}" x2="{960 - math.sin(a)*330:.0f}" y2="{600 + math.cos(a)*330:.0f}" stroke="{col}" stroke-width="7"/>'
b += '<path d="M843 290 A330 330 0 0 1 830 297" stroke="#fff" stroke-width="10"/>'
b += label(1420, 420, "BETWEEN 22.1° AND 24.5°", 56, "#ffe27a")
b += gold_plaque(960, 960, "OVER ABOUT 41,000 YEARS", 46)
page(out("d_rock"), "A GENTLE ROCK", bg_space(49), b)

# 52 d_models
def dial(cx, cy, swing, col, name):
    s = f'<path d="M{cx-200} {cy} A200 200 0 0 1 {cx+200} {cy}" fill="#1a2350" stroke="#fff" stroke-width="6"/>'
    a1, a2 = math.radians(-swing), math.radians(swing)
    s += f'<path d="M{cx} {cy} L{cx + 190*math.sin(a1):.0f} {cy - 190*math.cos(a1):.0f} A190 190 0 0 1 {cx + 190*math.sin(a2):.0f} {cy - 190*math.cos(a2):.0f} Z" fill="{col}" opacity="0.75"/>'
    s += f'<path d="M{cx} {cy} L{cx + 190*math.sin(math.radians(-6)):.0f} {cy - 190*math.cos(math.radians(-6)):.0f} A190 190 0 0 1 {cx + 190*math.sin(math.radians(6)):.0f} {cy - 190*math.cos(math.radians(6)):.0f} Z" fill="#8fd18a"/>'
    return s + label(cx, cy + 90, name, 46)
b = dial(560, 640, 80, "#d1495b", "OLD STUDY: HUGE SWINGS") + dial(1360, 640, 35, "#ffd14a", "NEWER: SMALLER, SLOWER")
b += label(960, 900, "GREEN = TODAY", 42, "#8fd18a")
page(out("d_models"), "SCIENTISTS DISAGREE", bg_space(52), b)

# 56 d_clock: the 24-hour day, locked
b = f'<g filter="url(#sh)"><circle cx="900" cy="560" r="300" fill="#fdf3dc" stroke="{K}" stroke-width="12"/>'
for k in range(24):
    a = k * math.pi / 12
    r1 = 250 if k % 6 else 220
    b += f'<line x1="{900 + math.sin(a)*r1:.0f}" y1="{560 - math.cos(a)*r1:.0f}" x2="{900 + math.sin(a)*280:.0f}" y2="{560 - math.cos(a)*280:.0f}" stroke="{K}" stroke-width="{10 if k % 6 == 0 else 5}"/>'
b += f'<line x1="900" y1="560" x2="900" y2="360" stroke="{K}" stroke-width="16" stroke-linecap="round"/><line x1="900" y1="560" x2="1040" y2="600" stroke="{K}" stroke-width="12" stroke-linecap="round"/><circle cx="900" cy="560" r="18" fill="{K}"/></g>'
b += ('<g filter="url(#sh)"><path d="M1340 560 v-80 a90 90 0 0 1 180 0 v80" stroke="#c3cad2" stroke-width="30" fill="none"/>'
      '<rect x="1300" y="550" width="260" height="220" rx="26" fill="url(#gold)" stroke="#5a3a08" stroke-width="6"/>'
      '<circle cx="1430" cy="640" r="24" fill="#5a3a08"/><rect x="1420" y="650" width="20" height="60" fill="#5a3a08"/></g>')
b += gold_plaque(900, 960, "24 HOURS, FOREVER", 52)
page(out("d_clock"), "THE DAY STOPS STRETCHING", bg_space(56), b)

# 63 d_fingernail
b = ('<g filter="url(#sh)"><rect x="360" y="500" width="1200" height="170" rx="14" fill="#f2d27a" stroke="#7a5410" stroke-width="6"/>'
     + "".join(f'<line x1="{400 + k*30}" y1="500" x2="{400 + k*30}" y2="{560 if k % 10 == 0 else 535}" stroke="#7a5410" stroke-width="4"/>' for k in range(39))
     + '</g>')
b += '<rect x="400" y="430" width="1140" height="40" rx="20" fill="#cfd6ff" opacity="0.4"/>'
b += arrow(400, 400, 1540, 400, "#ffe27a", 12)
b += label(960, 360, "3.8 CM A YEAR", 70, "#ffe27a")
b += moon(1700, 420, 90) + earth(210, 420, 110)
b += label(960, 790, "ABOUT AS FAST AS YOUR FINGERNAILS GROW", 50)
page(out("d_fingernail"), "THE MOON IS LEAVING", bg_space(63), b)

# 64 d_drift
b = earth(260, 560, 160) + moon(1250, 560, 90)
b += '<path d="M1250 560 m-120 0" />' + arrow(1360, 560, 1720, 560, "#ffe27a", 14, "20 14")
b += ('<g filter="url(#sh)"><path d="M930 930 q-10 -50 40 -60 l230 0 q40 0 40 30 l0 30 z" fill="#b8d08a" stroke="#1b1420" stroke-width="6"/>'
      '<path d="M960 875 l-30 -70 M985 870 l0 -75" stroke="#1b1420" stroke-width="7" stroke-linecap="round"/>'
      '<circle cx="930" cy="800" r="11" fill="#1b1420"/><circle cx="985" cy="790" r="11" fill="#1b1420"/>'
      '<circle cx="1120" cy="790" r="95" fill="#d98a4a" stroke="#1b1420" stroke-width="7"/>'
      '<path d="M1120 790 m0 -20 a20 20 0 1 1 -20 20 a40 40 0 0 1 40 -40 a60 60 0 0 1 60 60 a80 80 0 0 1 -80 80" stroke="#1b1420" stroke-width="7" fill="none"/></g>')
b += label(1110, 1000, "SLOWER THAN A SNAIL", 46, "#ffe27a")
b += label(960, 300, "HUNDREDS OF MILLIONS OF YEARS", 56)
page(out("d_drift"), "NO NEED TO PANIC", bg_space(64), b)

# ---------------- revision 2 (owner 2026-12-14): no beetles, awe material ----------------
# d_400: the eclipse coincidence
b = sun(1500, 520, 300) + moon(560, 520, 75)
b += '<circle cx="150" cy="520" r="34" fill="#fff" stroke="#1b1420" stroke-width="6"/><circle cx="160" cy="520" r="14" fill="#1b1420"/>'
for y in (445, 595):
    b += f'<line x1="184" y1="520" x2="1500" y2="{520 + (y - 520) * 4:.0f}" stroke="#ffe27a" stroke-width="4" stroke-dasharray="14 10" opacity="0.8"/>'
b += label(560, 690, "400x SMALLER", 48) + label(1500, 900, "400x FARTHER AWAY", 48, "#ffe27a")
page(out("d_400"), "A PERFECT COINCIDENCE", bg_space(70), b)

# d_rivers: one Fundy tide vs all the world's rivers
b = ('<g filter="url(#sh)"><path d="M260 860 q120 -420 360 -470 q160 -30 240 90 q-140 -40 -200 60 q120 -40 160 40 l40 280 z" fill="#4fb3ff" stroke="#0d2f66" stroke-width="8"/></g>')
b += label(560, 960, "ONE BAY OF FUNDY TIDE", 50, "#7fd0ff")
for k in range(7):
    b += f'<path d="M{1180 + k*60} 300 q-40 140 20 280 q50 120 -10 280" stroke="#7fd0ff" stroke-width="10" fill="none" opacity="0.85" stroke-linecap="round"/>'
b += label(1360, 960, "EVERY RIVER ON EARTH", 50)
b += '<path d="M900 480 L1040 600 L900 720" stroke="#1b1420" stroke-width="44" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M900 480 L1040 600 L900 720" stroke="#ffe27a" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
page(out("d_rivers"), "TWICE A DAY", bg_space(71), b)

# d_storeys: tide range as tall as a four-storey building
b = '<rect x="0" y="830" width="1920" height="250" fill="#6b4a2a"/>'
b += '<g filter="url(#sh)"><rect x="760" y="330" width="400" height="500" fill="#e9d3a8" stroke="#1b1420" stroke-width="8"/>'
for f in range(4):
    for w in range(3):
        b += f'<rect x="{800 + w*120}" y="{360 + f*120}" width="80" height="70" fill="#7fd0ff" stroke="#1b1420" stroke-width="5"/>'
    b += f'<line x1="760" y1="{450 + f*120}" x2="1160" y2="{450 + f*120}" stroke="#1b1420" stroke-width="4"/>'
b += '<path d="M730 330 L960 230 L1190 330 Z" fill="#c0503a" stroke="#1b1420" stroke-width="8"/></g>'
b += '<rect x="200" y="330" width="420" height="500" fill="#4fb3ff" opacity="0.55"/><rect x="1300" y="790" width="420" height="40" fill="#4fb3ff" opacity="0.55"/>'
b += label(410, 300, "HIGH TIDE", 54, "#7fd0ff") + label(1510, 760, "LOW TIDE", 54, "#7fd0ff")
b += arrow(660, 820, 660, 345, "#ffe27a", 12) + arrow(660, 345, 660, 820, "#ffe27a", 12)
b += gold_plaque(960, 960, "UP TO 16 METRES", 52)
page(out("d_storeys"), "THE BIGGEST TIDES ON EARTH", bg_space(72), b)

# d_plankton: moon up -> deep, moon down -> shallow
b = '<rect x="0" y="380" width="1920" height="700" fill="#0d3a66" opacity="0.85"/><line x1="0" y1="380" x2="1920" y2="380" stroke="#7fd0ff" stroke-width="8"/>'
b += '<line x1="960" y1="200" x2="960" y2="1000" stroke="#fff" stroke-width="4" stroke-dasharray="12 10" opacity="0.6"/>'
b += moon(300, 250, 60) + label(480, 330, "MOON UP", 48)
b += label(1440, 330, "MOON DOWN", 48, "#ffe27a")
import random as _r
rr = _r.Random(8)
for _ in range(90):
    b += f'<circle cx="{rr.gauss(480, 140):.0f}" cy="{rr.gauss(800, 50):.0f}" r="{rr.choice((5,7,9))}" fill="#9ff7d0" opacity="0.85"/>'
    b += f'<circle cx="{rr.gauss(1440, 140):.0f}" cy="{rr.gauss(470, 40):.0f}" r="{rr.choice((5,7,9))}" fill="#9ff7d0" opacity="0.85"/>'
b += arrow(260, 470, 260, 760, "#ffe27a", 12) + arrow(1660, 800, 1660, 500, "#ffe27a", 12)
page(out("d_plankton"), "THE MOONLIGHT MIGRATION", bg_space(73), b)

# d_no_weather: no wind, no rain, no oceans -> craters stay
b = '<ellipse cx="960" cy="700" rx="620" ry="170" fill="#8a8f9c" stroke="#1b1420" stroke-width="8"/>'
for cx, cy, r in ((760, 690, 90), (1110, 720, 60), (960, 640, 40), (1260, 660, 30)):
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.4:.0f}" fill="#6b707c" stroke="#1b1420" stroke-width="5"/>'
icons = ((520, 330, '<path d="M470 320 h90 a25 25 0 1 0 -25 -25 M470 350 h120 a25 25 0 1 1 -25 25" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/>'),
         (960, 330, '<path d="M910 330 a50 50 0 0 1 100 0 z" fill="#cfd6ff"/><path d="M930 360 l-10 30 M960 360 l-10 30 M990 360 l-10 30" stroke="#7fd0ff" stroke-width="8" stroke-linecap="round"/>'),
         (1400, 330, WAVE(1400, 315)))
for x, y, inner in icons:
    b += icon_circle(x, y, 95, inner) + f'<line x1="{x-70}" y1="{y-70}" x2="{x+70}" y2="{y+70}" stroke="#d1495b" stroke-width="18" stroke-linecap="round"/>'
b += label(960, 960, "NOTHING WEARS THE CRATERS AWAY", 52, "#ffe27a")
page(out("d_no_weather"), "THE MOON NEVER FORGETS", bg_space(74), b)

# d_earthshine: Sun -> Earth -> Moon -> you
b = sun(220, 300, 130) + earth(1000, 300, 170) + moon(1640, 760, 110)
b += '<path d="M1640 760 m0 -110 a110 110 0 0 1 0 220 a70 110 0 0 0 0 -220" fill="#fffbe0"/>'
b += arrow(370, 300, 800, 300, "#ffe27a", 10) + arrow(1150, 400, 1520, 680, "#7fd0ff", 10, "18 12")
b += arrow(1540, 820, 1040, 900, "#cfd6ff", 8, "14 10")
b += '<circle cx="960" cy="905" r="34" fill="#fff" stroke="#1b1420" stroke-width="6"/><circle cx="950" cy="905" r="14" fill="#1b1420"/>'
b += label(1330, 470, "EARTHSHINE", 54, "#7fd0ff")
page(out("d_earthshine"), "EARTH'S REFLECTION", bg_space(75), b)
print("cards written:", len(os.listdir(D)))
