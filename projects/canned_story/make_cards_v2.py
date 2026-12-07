"""Canned food cards, v2 illustrated style. Writes cards/<id>.html; render with pipeline/render_cards.py."""
import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from cardkit import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards"); os.makedirs(D, exist_ok=True)
def out(cid): return os.path.join(D, cid + ".html")

# 17 "That's a fortune. Enough to change your life."
b = table(800)
b += '<ellipse cx="900" cy="560" rx="560" ry="420" fill="#ffd36b" opacity="0.18" filter="url(#glow)"/>'
# purse
b += ('<g filter="url(#sh)"><path d="M700 470 Q600 760 700 840 Q900 930 1100 840 Q1200 760 1100 470 Z" fill="url(#leather)" stroke="#24181c" stroke-width="7" stroke-linejoin="round"/>'
      '<path d="M720 500 Q640 760 730 820" stroke="#f2c28a" stroke-opacity="0.35" stroke-width="18" fill="none" stroke-linecap="round"/>'
      '<path d="M690 470 Q900 400 1110 470 Q1060 520 900 520 Q740 520 690 470 Z" fill="#7a4420" stroke="#24181c" stroke-width="6"/>'
      '<path d="M705 540 Q900 600 1095 540" stroke="#f3e2b8" stroke-width="5" stroke-dasharray="14 12" fill="none"/>'
      '<path d="M760 505 Q900 560 1040 505" stroke="#c43a3a" stroke-width="14" fill="none" stroke-linecap="round"/>'
      '<path d="M1040 505 Q1110 560 1080 640 M1040 505 Q1130 520 1150 600" stroke="#c43a3a" stroke-width="12" fill="none" stroke-linecap="round"/>'
      '<circle cx="1080" cy="646" r="14" fill="#e9b44c" stroke="#24181c" stroke-width="4"/><circle cx="1150" cy="606" r="14" fill="#e9b44c" stroke="#24181c" stroke-width="4"/></g>')
# coins spilling out of the top and piled on the table
r = random.Random(5)
for k in range(16):
    b += coin_flat(760 + r.random() * 280, 470 - r.random() * 70, 44 + r.random() * 10, 0.4, r.uniform(-25, 25))
for k in range(30):
    x = 340 + r.random() * 1150
    if 650 < x < 1150: continue
    b += coin_flat(x, 880 + r.random() * 90, 44 + r.random() * 12, 0.36, r.uniform(-10, 10))
b += coin_up(560, 760, 62) + coin_up(1250, 740, 58) + coin_up(1340, 800, 46)
for x, y, s in ((640, 380, 1.2), (1160, 420, 0.9), (900, 330, 1.4), (500, 640, 0.7), (1290, 610, 0.8), (980, 700, 0.6)):
    b += sparkle(x, y, s)
b += byte("10_shocked_with_both_hands", 1620, 1000, 620)
b += gold_plaque(900, 990, "12,000 FRANCS", 74)
page(out("d_prize"), "NAPOLEON'S PRIZE", bg_velvet(), b)

# 6 "the can was invented almost fifty years before anyone invented the can opener"
b = table(760, "#9a5c2c")
b += '<ellipse cx="380" cy="520" rx="300" ry="260" fill="#fff2c0" opacity="0.18" filter="url(#glow)"/><ellipse cx="1540" cy="520" rx="300" ry="260" fill="#fff2c0" opacity="0.18" filter="url(#glow)"/>'
b += can3d(380, 620, 1.25)
b += claw3d(1540, 560, 1.15, 12)
# calendar pages flying between them
r = random.Random(3)
yrs = [1820, 1830, 1840, 1850]
for k, yv in enumerate(yrs):
    x = 700 + k * 175; y = 520 - 120 * __import__("math").sin(3.1416 * (k + 0.5) / len(yrs)) + r.uniform(-15, 15); rot = r.uniform(-18, 18)
    b += (f'<g transform="rotate({rot:.0f} {x} {y:.0f})" filter="url(#shs)"><rect x="{x - 52}" y="{y - 64:.0f}" width="104" height="128" rx="8" fill="#fffaf0" stroke="#24181c" stroke-width="4"/>'
          f'<rect x="{x - 52}" y="{y - 64:.0f}" width="104" height="34" rx="8" fill="#d1495b" stroke="#24181c" stroke-width="4"/>'
          f'<text x="{x}" y="{y + 36:.0f}" font-size="38" fill="#24181c" text-anchor="middle">{yv}</text></g>')
b += plaque(380, 900, "CAN: 1810", 54, "url(#blue3d)") + plaque(1540, 900, "OPENER: 1855", 54)
b += ('<g filter="url(#sh)"><path d="M560 250 L1360 250 L1330 300 L1360 350 L560 350 L590 300 Z" fill="url(#red3d)" stroke="#24181c" stroke-width="6" stroke-linejoin="round"/>'
      '<text x="960" y="325" font-size="78" fill="#fff" text-anchor="middle" stroke="#24181c" stroke-width="5" paint-order="stroke">ALMOST 50 YEARS</text></g>')
page(out("d_gap"), "THE 50-YEAR GAP", bg_wood_wall(), b)

import math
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

def frame_panel(x, y, w, h, inner, cap, rot=0):
    return (f'<g transform="rotate({rot} {x + w/2} {y + h/2})"><g filter="url(#sh)"><rect x="{x - 18}" y="{y - 18}" width="{w + 36}" height="{h + 36}" rx="14" fill="url(#gold)" stroke="#4a2c06" stroke-width="5"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fdf3dc" stroke="#4a2c06" stroke-width="4"/></g>'
            f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 500 500">{inner}</svg></g>' + plaque(x + w/2, y + h + 70, cap, 42))

# 8 teaser: "you'll meet a man who sealed a whole sheep in a jar, sailors attacking cans with bayonets, and an explorer famous for eating his own boots"
sheep = ('<rect width="500" height="500" fill="#e9dcc0"/><rect y="380" width="500" height="120" fill="#a8743a"/>'
         '<g filter="url(#sh)"><rect x="110" y="110" width="280" height="330" rx="60" fill="#d8eef4" fill-opacity="0.85" stroke="#24181c" stroke-width="7"/>'
         '<rect x="140" y="70" width="220" height="60" rx="12" fill="url(#leather)" stroke="#24181c" stroke-width="6"/>'
         '<path d="M140 100 L360 100" stroke="#5e3315" stroke-width="4"/></g>'
         + "".join(f'<circle cx="{250 + dx}" cy="{290 + dy}" r="46" fill="#fff" stroke="#24181c" stroke-width="5"/>' for dx, dy in ((-60, -20), (0, -50), (60, -20), (70, 35), (0, 40), (-70, 35)))
         + '<ellipse cx="170" cy="250" rx="40" ry="34" fill="#3a3030"/><circle cx="160" cy="244" r="6" fill="#fff"/><circle cx="182" cy="244" r="6" fill="#fff"/>'
         '<path d="M210 360 L210 410 M290 360 L290 410" stroke="#24181c" stroke-width="10" stroke-linecap="round"/>'
         '<rect x="150" y="140" width="22" height="270" rx="11" fill="#fff" opacity="0.5"/>')
bayo = ('<rect width="500" height="500" fill="#2d3a4a"/><rect y="380" width="500" height="120" fill="#5a4030"/>'
        + f'<g transform="translate(-130 -110) scale(1.0)">{can3d(400, 470, 1.15)}</g>'
        + '<g transform="rotate(32 260 200)" filter="url(#sh)"><path d="M250 -20 L272 -20 L280 250 L261 310 L242 250 Z" fill="url(#steel)" stroke="#24181c" stroke-width="5" stroke-linejoin="round"/>'
        '<rect x="232" y="-40" width="58" height="40" rx="6" fill="#7d848c" stroke="#24181c" stroke-width="5"/></g>'
        + "".join(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#ffd36b" stroke-width="8" stroke-linecap="round"/>' for x1, y1, x2, y2 in ((150, 230, 110, 200), (160, 190, 140, 140), (360, 230, 400, 200), (350, 190, 380, 150))))
boot = ('<rect width="500" height="500" fill="#cfe4ee"/><rect y="380" width="500" height="120" fill="#ffffff"/><rect y="380" width="500" height="120" filter="url(#icef)" opacity="0.5"/>'
        '<g filter="url(#sh)"><path d="M140 90 L300 90 L300 300 Q420 310 440 390 L440 420 L140 420 Z" fill="url(#leather)" stroke="#24181c" stroke-width="7" stroke-linejoin="round"/>'
        '<path d="M140 390 L440 390" stroke="#24181c" stroke-width="7"/><path d="M140 405 L440 405" stroke="#3a1e0a" stroke-width="20"/>'
        + "".join(f'<path d="M{190} {130 + k*45} L{260} {130 + k*45}" stroke="#f3e2b8" stroke-width="6" stroke-linecap="round"/>' for k in range(4))
        + '</g><path d="M300 90 Q270 115 300 140 Q262 160 300 185 Q270 205 300 230 L330 230 L330 90 Z" fill="#cfe4ee"/>'
        '<path d="M300 90 Q270 115 300 140 Q262 160 300 185 Q270 205 300 230" fill="none" stroke="#24181c" stroke-width="6"/>')
b = bg_velvet("#1d2d4a", "#0a0f1c")
b += frame_panel(150, 300, 460, 460, sheep, "A SHEEP IN A JAR", -3) + frame_panel(730, 280, 460, 460, bayo, "BAYONET VS CAN", 2) + frame_panel(1310, 300, 460, 460, boot, "BOOTS FOR DINNER", -2)
page(out("d_teaser"), "COMING UP...", "", b)

# 15 "Armies lost more men to hunger and disease than to battles."
b = bg_dusk()
for k in range(3): b += soldier(330 + k * 110, 620, 1.0)
r = random.Random(8)
for row in range(3):
    for k in range(7):
        b += soldier(930 + k * 115 + (row % 2) * 50, 380 + row * 150 + r.uniform(-6, 6), 0.95, slump=1.0, col="#3b4f6e")
def sword(rot):
    return (f'<g transform="rotate({rot})"><path d="M-8 -150 L0 -175 L8 -150 L8 40 L-8 40 Z" fill="url(#steel)" stroke="#24181c" stroke-width="4" stroke-linejoin="round"/>'
            '<rect x="-42" y="40" width="84" height="16" rx="6" fill="url(#gold)" stroke="#24181c" stroke-width="4"/>'
            '<rect x="-9" y="56" width="18" height="56" rx="6" fill="url(#woodh)" stroke="#24181c" stroke-width="4"/><circle cx="0" cy="118" r="12" fill="url(#gold)" stroke="#24181c" stroke-width="4"/></g>')
b += f'<g filter="url(#sh)" transform="translate(440 470) scale(0.9)">{sword(-38)}{sword(38)}</g>'
b += plaque(440, 940, "BATTLES", 54, "url(#blue3d)") + plaque(1330, 940, "HUNGER &amp; DISEASE", 54)
page(out("d_hunger"), "WHAT KILLED MORE SOLDIERS?", "", b)

# 29 germs: heat kills them, the seal keeps new ones out
def germ(x, y, s=1.0, dead=False, col="#8fd45a"):
    sp = "".join(f'<path d="M{x + 30*s*math.cos(a):.0f} {y + 24*s*math.sin(a):.0f} L{x + 44*s*math.cos(a):.0f} {y + 36*s*math.sin(a):.0f}" stroke="#24181c" stroke-width="{4*s:.1f}" stroke-linecap="round"/>' for a in [i * 0.785 for i in range(8)])
    eyes = (f'<path d="M{x - 13*s:.0f} {y - 8*s:.0f} l{8*s:.0f} {8*s:.0f} m0 {-8*s:.0f} l{-8*s:.0f} {8*s:.0f} M{x + 5*s:.0f} {y - 8*s:.0f} l{8*s:.0f} {8*s:.0f} m0 {-8*s:.0f} l{-8*s:.0f} {8*s:.0f}" stroke="#24181c" stroke-width="{3*s:.1f}"/>' if dead else
            f'<circle cx="{x - 9*s:.0f}" cy="{y - 4*s:.0f}" r="{5*s:.1f}" fill="#24181c"/><circle cx="{x + 9*s:.0f}" cy="{y - 4*s:.0f}" r="{5*s:.1f}" fill="#24181c"/>'
            f'<path d="M{x - 8*s:.0f} {y + 10*s:.0f} Q{x:.0f} {y + 4*s:.0f} {x + 8*s:.0f} {y + 10*s:.0f}" stroke="#24181c" stroke-width="{3*s:.1f}" fill="none"/>')
    return f'<g opacity="{0.55 if dead else 1}">{sp}<ellipse cx="{x}" cy="{y}" rx="{32*s:.0f}" ry="{26*s:.0f}" fill="{"#9aa08a" if dead else col}" stroke="#24181c" stroke-width="{4*s:.1f}"/>{eyes}</g>'
b = bg_lab()
b += '<rect x="0" y="860" width="1920" height="220" fill="#24323a"/><rect x="0" y="860" width="1920" height="8" fill="#5fb0c0" opacity="0.4"/>'
# stove + flames
b += '<g filter="url(#sh)"><rect x="660" y="820" width="460" height="70" rx="12" fill="#3a3f46" stroke="#24181c" stroke-width="5"/></g>'
for k in range(5):
    x = 720 + k * 85
    b += (f'<path d="M{x} 820 Q{x - 34} 770 {x} 700 Q{x + 34} 770 {x} 820 Z" fill="#ff8a2a" stroke="#c43a1a" stroke-width="3"/>'
          f'<path d="M{x} 818 Q{x - 16} 790 {x} 750 Q{x + 16} 790 {x} 818 Z" fill="#ffe27a"/>')
b += '<ellipse cx="890" cy="660" rx="300" ry="200" fill="#ff8a2a" opacity="0.25" filter="url(#glow)"/>'
# jar
b += ('<g filter="url(#sh)"><rect x="690" y="330" width="400" height="390" rx="70" fill="#cfeaf3" fill-opacity="0.75" stroke="#24181c" stroke-width="7"/>'
      '<rect x="670" y="280" width="440" height="72" rx="14" fill="#3d8b8b" stroke="#24181c" stroke-width="6"/>'
      '<rect x="670" y="280" width="440" height="24" rx="12" fill="url(#gloss)"/>'
      '<rect x="720" y="360" width="26" height="330" rx="13" fill="#fff" opacity="0.5"/></g>')
r = random.Random(4)
for k in range(8): b += germ(760 + r.random() * 260, 420 + r.random() * 250, 0.85, dead=True)
# germs outside, bouncing off the lid
for x, y in ((1290, 300), (1400, 380), (1330, 470)): b += germ(x, y, 1.1, col="#a8e06a")
b += '<path d="M1230 320 Q1180 300 1130 310" stroke="#fff" stroke-width="7" fill="none" marker-end="url(#ah)" stroke-dasharray="2 14" stroke-linecap="round"/>'
b += '<path d="M1135 270 L1160 230 M1150 300 L1195 285" stroke="#ffd36b" stroke-width="7" stroke-linecap="round"/>'
b += plaque(360, 760, "HEAT KILLS GERMS", 50) + '<path d="M560 780 Q620 800 660 830" stroke="#fff" stroke-width="7" fill="none" marker-end="url(#ah)" stroke-linecap="round"/>'
b += plaque(1520, 640, "THE SEAL KEEPS", 50, "url(#blue3d)") + plaque(1520, 740, "NEW ONES OUT", 50, "url(#blue3d)")
page(out("d_germs"), "WHY IT WORKED", "", b)

# 58 "The permafrost had kept the sailors almost perfectly preserved, for nearly a hundred and forty years."
b = bg_ice()
b += '<path d="M0 820 Q480 780 960 810 Q1440 840 1920 800 L1920 1080 L0 1080 Z" fill="#e9f4fa"/><path d="M0 820 Q480 780 960 810 Q1440 840 1920 800 L1920 1080 L0 1080 Z" filter="url(#icef)" opacity="0.6"/>'
b += ('<g filter="url(#sh)"><path d="M560 330 L1300 300 L1360 860 L520 880 Z" fill="#bfe6f5" fill-opacity="0.92" stroke="#2a5a78" stroke-width="7" stroke-linejoin="round"/>'
      '<path d="M560 330 L1300 300 L1360 860 L520 880 Z" filter="url(#icef)" opacity="0.7"/>'
      '<path d="M600 380 L860 368 M610 430 L740 425 M1200 800 L1310 795 M1250 360 L1270 520" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="0.85"/>'
      '<path d="M700 600 L780 560 L820 620 L900 590 M1100 700 L1160 650 L1190 720" stroke="#7fb6cf" stroke-width="4" fill="none"/></g>')
b += '<text x="940" y="640" font-size="170" fill="#2a5a78" text-anchor="middle" opacity="0.85">1846</text>'
b += '<path d="M1380 590 L1560 590" stroke="#fff" stroke-width="14" stroke-linecap="round" marker-end="url(#ah)"/>'
b += title3d(1580, 640, "1984", 130, "url(#red3d)")
for i in range(40):
    rr = random.Random(i + 300); b += f'<circle cx="{rr.random()*1920:.0f}" cy="{rr.random()*1080:.0f}" r="{2 + rr.random()*4:.1f}" fill="#fff" opacity="0.8"/>'
b += plaque(940, 980, "NEARLY 140 YEARS", 62)
page(out("d_ice"), "FROZEN IN TIME", "", b)

# 59 "the sailors had very high levels of lead"
b = bg_lab()
b += '<rect x="0" y="880" width="1920" height="200" fill="#24323a"/>'
b += ('<g filter="url(#sh)"><rect x="280" y="290" width="1360" height="600" rx="24" fill="#0f2028" stroke="#5fb0c0" stroke-width="5"/></g>'
      + "".join(f'<path d="M340 {y} L1580 {y}" stroke="#5fb0c0" stroke-opacity="0.18" stroke-width="2"/>' for y in range(360, 840, 80)))
b += ('<g filter="url(#sh)"><rect x="520" y="740" width="300" height="100" rx="10" fill="url(#blue3d)" stroke="#24181c" stroke-width="5"/>'
      '<rect x="1100" y="360" width="300" height="480" rx="10" fill="url(#red3d)" stroke="#24181c" stroke-width="5"/>'
      '<rect x="1112" y="372" width="60" height="456" rx="8" fill="url(#gloss)" opacity="0.6"/></g>')
b += '<ellipse cx="1250" cy="400" rx="260" ry="160" fill="#ff4a5a" opacity="0.28" filter="url(#glow)"/>'
b += '<g filter="url(#sh)"><path d="M1250 230 L1310 330 L1190 330 Z" fill="#ffd36b" stroke="#24181c" stroke-width="5" stroke-linejoin="round"/><text x="1250" y="320" font-size="70" fill="#24181c" text-anchor="middle">!</text></g>'
b += plaque(670, 960, "NORMAL", 50, "url(#blue3d)") + plaque(1250, 960, "FRANKLIN CREW", 50)
page(out("d_lead"), "LEAD LEVELS", "", b)

# 61 suspects: the cans? the water pipes? life back home?
def polaroid(x, y, inner, cap, rot):
    return (f'<g transform="rotate({rot} {x + 210} {y + 250})"><g filter="url(#sh)"><rect x="{x}" y="{y}" width="420" height="500" rx="6" fill="#fbf7ee"/></g>'
            f'<svg x="{x + 25}" y="{y + 25}" width="370" height="360" viewBox="0 0 370 360">{inner}</svg>'
            f'<text x="{x + 210}" y="{y + 460}" font-size="46" fill="#24181c" text-anchor="middle">{cap}</text>'
            f'<circle cx="{x + 210}" cy="{y + 14}" r="16" fill="#d1495b" stroke="#24181c" stroke-width="4"/>'
            f'<text x="{x + 370}" y="{y + 110}" font-size="120" fill="#d1495b" text-anchor="middle" stroke="#24181c" stroke-width="5" paint-order="stroke">?</text></g>')
b = ('<rect width="1920" height="1080" fill="#b07a48"/><rect width="1920" height="1080" filter="url(#velvetf)" opacity="0.9"/>'
     + "".join(f'<circle cx="{random.Random(i).random()*1920:.0f}" cy="{random.Random(i+5).random()*1080:.0f}" r="{2 + random.Random(i+9).random()*3:.1f}" fill="#7a4a24" opacity="0.6"/>' for i in range(400))
     + '<rect width="1920" height="1080" fill="url(#spot)"/>')
b += '<path d="M380 370 Q700 470 960 360 Q1240 470 1540 380" stroke="#c4202c" stroke-width="6" fill="none"/>'
pipes = ('<rect width="370" height="360" fill="#3a4450"/>'
         '<path d="M0 120 L200 120 Q260 120 260 180 L260 300" fill="none" stroke="url(#steel)" stroke-width="70" stroke-linejoin="round"/>'
         '<path d="M0 120 L200 120 Q260 120 260 180 L260 300" fill="none" stroke="#24181c" stroke-width="4" opacity="0.4"/>'
         '<rect x="210" y="290" width="100" height="26" rx="6" fill="#8a9098" stroke="#24181c" stroke-width="4"/>'
         '<path d="M260 320 Q246 344 260 352 Q274 344 260 320 Z" fill="#7fc6e0" stroke="#24181c" stroke-width="3"/>')
home = ('<rect width="370" height="360" fill="#9cc7dc"/><rect y="270" width="370" height="90" fill="#6a994e"/>'
        '<g filter="url(#shs)"><path d="M70 170 L185 70 L300 170 Z" fill="url(#red3d)" stroke="#24181c" stroke-width="5" stroke-linejoin="round"/>'
        '<rect x="90" y="170" width="190" height="130" fill="#f0dcb0" stroke="#24181c" stroke-width="5"/>'
        '<rect x="165" y="215" width="44" height="85" fill="#8a4a24" stroke="#24181c" stroke-width="4"/>'
        '<rect x="110" y="195" width="40" height="36" fill="#bfe6f5" stroke="#24181c" stroke-width="4"/><rect x="225" y="195" width="40" height="36" fill="#bfe6f5" stroke="#24181c" stroke-width="4"/>'
        '<rect x="240" y="90" width="26" height="50" fill="#8a4a24" stroke="#24181c" stroke-width="4"/></g>')
cans = '<rect width="370" height="360" fill="#e9dcc0"/>' + f'<g transform="translate(-210 -250)">{can3d(390, 450, 1.1)}</g>'
b += polaroid(170, 330, cans, "THE CANS?", -5) + polaroid(750, 310, pipes, "THE WATER PIPES?", 3) + polaroid(1330, 330, home, "LIFE BACK HOME?", -3)
page(out("d_suspects"), "THE SUSPECTS", "", b)

# 69 Warner 1858: "looked like a bayonet and a sickle glued together"
def warner(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)">'
            '<rect x="-34" y="0" width="68" height="300" rx="26" fill="url(#woodh)" stroke="#24181c" stroke-width="6"/>'
            + "".join(f'<path d="M{-16 + k*10} 20 Q{-8 + k*10} 150 {-16 + k*10} 280" stroke="#4a2410" stroke-opacity="0.4" stroke-width="3" fill="none"/>' for k in range(4))
            + '<rect x="-42" y="-24" width="84" height="32" rx="8" fill="url(#steel)" stroke="#24181c" stroke-width="5"/>'
            '<path d="M-14 -24 L-14 -260 L0 -340 L14 -260 L14 -24 Z" fill="url(#steel)" stroke="#24181c" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M-4 -40 L-4 -270" stroke="#fff" stroke-width="5" opacity="0.8" stroke-linecap="round"/>'
            '<path d="M14 -60 Q170 -70 180 -230 Q130 -120 14 -120 Z" fill="url(#steel)" stroke="#24181c" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M30 -80 Q130 -90 160 -190" stroke="#fff" stroke-width="4" opacity="0.7" fill="none"/></g>')
b = bg_wood_wall("#5a3a22", "#2e1a0c") + table(830)
b += '<ellipse cx="900" cy="560" rx="420" ry="360" fill="#fff2c0" opacity="0.15" filter="url(#glow)"/>'
b += f'<g transform="rotate(-18 900 640)">{warner(900, 640, 1.25)}</g>'
b += plaque(400, 360, "PART BAYONET", 52, "url(#blue3d)") + '<path d="M645 350 Q700 300 735 265" stroke="#fff" stroke-width="8" fill="none" marker-end="url(#ah)" stroke-linecap="round"/>'
b += plaque(1520, 470, "PART SICKLE", 52) + '<path d="M1290 470 Q1150 470 1060 405" stroke="#fff" stroke-width="8" fill="none" marker-end="url(#ah)" stroke-linecap="round"/>'
b += gold_plaque(1500, 960, "PATENTED 1858", 56)
page(out("d_warner"), "EZRA WARNER'S OPENER", "", b)

# 72 Lyman 1870: rolling wheel
def lyman(x, y, s=1.0):
    spokes = "".join(f'<path d="M0 0 L{58*math.cos(a):.0f} {58*math.sin(a):.0f}" stroke="#24181c" stroke-width="4"/>' for a in [i * 0.785 for i in range(8)])
    teeth = "".join(f'<path d="M{64*math.cos(a):.0f} {64*math.sin(a):.0f} L{74*math.cos(a + 0.1):.0f} {74*math.sin(a + 0.1):.0f}" stroke="#24181c" stroke-width="5"/>' for a in [i * 0.39 for i in range(16)])
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)"><rect x="-300" y="-24" width="330" height="48" rx="22" fill="url(#woodh)" stroke="#24181c" stroke-width="6"/>'
            '<rect x="-20" y="-30" width="90" height="60" rx="10" fill="url(#steel)" stroke="#24181c" stroke-width="5"/>'
            f'<g transform="translate(70 40)">{teeth}<circle r="66" fill="url(#steel)" stroke="#24181c" stroke-width="6"/>{spokes}<circle r="14" fill="#24181c"/></g></g>')
b = bg_wood_wall("#6a4226", "#38200e") + table(830)
b += '<ellipse cx="1060" cy="600" rx="420" ry="320" fill="#fff2c0" opacity="0.16" filter="url(#glow)"/>'
b += can3d(1100, 690, 1.6) + f'<g transform="rotate(-6 1060 480)">{lyman(1060, 480, 1.25)}</g>'
b += plaque(420, 520, "ROLLING WHEEL", 54) + '<path d="M690 540 Q900 600 1120 560" stroke="#fff" stroke-width="8" fill="none" marker-end="url(#ah)" stroke-linecap="round"/>'
b += gold_plaque(420, 960, "1870", 64)
page(out("d_wheel"), "WILLIAM LYMAN'S OPENER", "", b)

# 73 "And today? Most cans don't even need an opener. You just pull a ring."
def hammer3d(x, y, s=1.0, rot=-25):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" filter="url(#sh)"><rect x="-14" y="-10" width="28" height="220" rx="12" fill="url(#woodh)" stroke="#24181c" stroke-width="5"/>'
            '<path d="M-70 -50 L60 -50 L80 -30 L80 0 L-70 0 Z" fill="url(#steel)" stroke="#24181c" stroke-width="5" stroke-linejoin="round"/></g>')
def ring3d(x, y, s=1.0):
    return (can3d(x, y, s) + f'<ellipse cx="{x + 10*s:.0f}" cy="{y - 112*s:.0f}" rx="{40*s:.0f}" ry="{12*s:.0f}" fill="none" stroke="#5a6169" stroke-width="{4*s:.1f}"/>'
            f'<g filter="url(#shs)"><ellipse cx="{x + 30*s:.0f}" cy="{y - 122*s:.0f}" rx="{30*s:.0f}" ry="{12*s:.0f}" fill="none" stroke="url(#steel)" stroke-width="{10*s:.1f}"/>'
            f'<ellipse cx="{x + 30*s:.0f}" cy="{y - 122*s:.0f}" rx="{30*s:.0f}" ry="{12*s:.0f}" fill="none" stroke="#24181c" stroke-width="{2*s:.1f}"/></g>')
b = bg_velvet("#22314a", "#0b111c") + table(760, "#6a4a30")
items = [(hammer3d(270, 560, 1.0), "1810s"), (claw3d(590, 560, 0.85, 10), "1855"), (f'<g transform="rotate(-10 930 560)">{warner(930, 560, 0.7)}</g>', "1858"),
         (f'<g transform="rotate(-8 1270 560)">{lyman(1330, 640, 0.7)}</g>', "1870"), (ring3d(1630, 600, 1.0), "TODAY")]
for k, (ic, yr) in enumerate(items):
    x = 270 + k * 340
    b += f'<ellipse cx="{x}" cy="640" rx="150" ry="120" fill="#fff2c0" opacity="{0.28 if yr == "TODAY" else 0.1}" filter="url(#glow)"/>' + ic
    b += plaque(x, 900, yr, 48, "url(#red3d)" if yr == "TODAY" else "url(#blue3d)")
    if k: b += f'<path d="M{x - 250} 900 L{x - 110} 900" stroke="#fff" stroke-width="7" marker-end="url(#ah)" stroke-linecap="round" opacity="0.85"/>'
for x, y, s in ((1560, 380, 1.0), (1720, 430, 0.7), (1640, 330, 0.6)): b += sparkle(x, y, s)
page(out("d_openers"), "HOW WE OPENED CANS", "", b)

# 68 "Then cans got thinner. Steel replaced heavy iron."
def iron_can(cx, cy, s=1.0):
    w, h = 230 * s, 250 * s; x, y = cx - w / 2, cy - h / 2; ry = 30 * s
    g = (f'<defs><linearGradient id="iron" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1e2226"/><stop offset="0.25" stop-color="#5a6066"/>'
         f'<stop offset="0.4" stop-color="#3c4146"/><stop offset="1" stop-color="#16191c"/></linearGradient></defs>')
    g += f'<g filter="url(#sh)"><ellipse cx="{cx}" cy="{y + h:.0f}" rx="{w/2:.0f}" ry="{ry:.0f}" fill="#202428" stroke="{INK}" stroke-width="5"/>'
    g += f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="url(#iron)"/>'
    r = random.Random(11)
    for k in range(9):
        g += f'<ellipse cx="{x + r.uniform(0.1, 0.9) * w:.0f}" cy="{y + r.uniform(0.15, 0.9) * h:.0f}" rx="{r.uniform(10, 26) * s:.0f}" ry="{r.uniform(6, 14) * s:.0f}" fill="#8a4a22" opacity="0.55"/>'
    for f in (0.1, 0.9):
        g += f'<path d="M{x:.0f} {y + h*f:.0f} Q{cx} {y + h*f + ry:.0f} {x + w:.0f} {y + h*f:.0f}" stroke="{INK}" stroke-width="6" fill="none"/>'
        for k in range(1, 8):
            t = k / 8; px = x + w * t; py = y + h * f + ry * 4 * t * (1 - t) * 0.95
            g += f'<circle cx="{px:.0f}" cy="{py + 14*s:.0f}" r="{6*s:.0f}" fill="#6a7076" stroke="{INK}" stroke-width="2"/>'
    g += f'<path d="M{x:.0f} {y:.0f} L{x:.0f} {y + h:.0f} M{x + w:.0f} {y:.0f} L{x + w:.0f} {y + h:.0f}" stroke="{INK}" stroke-width="6"/>'
    g += f'<ellipse cx="{cx}" cy="{y:.0f}" rx="{w/2:.0f}" ry="{ry:.0f}" fill="#4a5056" stroke="{INK}" stroke-width="6"/>'
    g += f'<ellipse cx="{cx}" cy="{y:.0f}" rx="{w*0.4:.0f}" ry="{ry*0.75:.0f}" fill="#33383d" stroke="#1a1d20" stroke-width="4"/>'
    return g + '</g>'
b = table(760, "#7a4a26")
b += '<ellipse cx="520" cy="560" rx="320" ry="260" fill="#fff2c0" opacity="0.12" filter="url(#glow)"/><ellipse cx="1400" cy="560" rx="320" ry="260" fill="#fff2c0" opacity="0.22" filter="url(#glow)"/>'
b += iron_can(520, 600, 1.3)
b += can3d(1400, 620, 1.1)
b += '<path d="M800 560 L1160 560" stroke="#fff" stroke-width="12" marker-end="url(#ah)" stroke-linecap="round" opacity="0.9"/>'
for xx, yy, ss in ((1300, 400, 0.9), (1520, 450, 0.7)): b += sparkle(xx, yy, ss)
b += plaque(520, 900, "HEAVY IRON", 54, "url(#blue3d)") + plaque(1400, 900, "THIN STEEL", 54)
page(out("d_steel"), "CANS GET THINNER", bg_wood_wall(), b)
