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
