"""Diagram cards for the canned food video (no GPU). Writes cards/<id>.html; render with pipeline/render_cards.py.
Numbers only where the narration says them; everything else is qualitative."""
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards"); os.makedirs(D, exist_ok=True)
INK, RED, GOLD, SILV, TEAL, GREEN, BLUE, CREAM = "#2b2024", "#d1495b", "#e9b44c", "#c9cdd2", "#3d8b8b", "#6a994e", "#3a6ea5", "#fdf3dc"
DEFS = f'''<defs>
<radialGradient id="vig" cx="0.5" cy="0.45" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#5a3a1c" stop-opacity="0.35"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe29a"/><stop offset="0.55" stop-color="#e9b44c"/><stop offset="1" stop-color="#a8741c"/></linearGradient>
<linearGradient id="silver" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.5" stop-color="#c9cdd2"/><stop offset="1" stop-color="#7d848c"/></linearGradient>
<linearGradient id="copper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2b38a"/><stop offset="0.5" stop-color="#c46a3a"/><stop offset="1" stop-color="#7a3a1c"/></linearGradient>
<linearGradient id="noteg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e3efd2"/><stop offset="1" stop-color="#b9d3a0"/></linearGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#3b2410" flood-opacity="0.35"/></filter>
<pattern id="dots" width="36" height="36" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="2" fill="#c9a877" opacity="0.35"/></pattern>
<marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="{RED}"/></marker>
</defs>'''
def page(cid, title, body, sub="", tcol=INK):
    t = (f'<text x="110" y="150" font-size="88" fill="{tcol}" stroke="{"#00000000" if tcol == INK else INK}" stroke-width="6" paint-order="stroke">{title}</text>'
         f'<rect x="110" y="172" width="{min(1700, 46 * len(title))}" height="12" rx="6" fill="{RED}"/>')
    if sub: t += f'<text x="110" y="240" font-size="46" fill="#7a5a3a">{sub}</text>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">{DEFS}'
           f'<rect width="1920" height="1080" fill="#f3e3c3"/><rect width="1920" height="1080" fill="url(#dots)"/>'
           f'<g transform="translate(144 50) scale(0.85)">{body}</g>{t}'
           f'<rect width="1920" height="1080" fill="url(#vig)" pointer-events="none"/></svg>')
    open(os.path.join(D, cid + ".html"), "w").write('<!doctype html><html><head><meta charset="utf-8">'
        '<link rel="stylesheet" href="../../../assets/cards/card.css"></head><body>' + svg + '</body></html>')
def pill(x, y, txt, fill=RED, size=44, col="#fff"):
    w = size * 0.56 * len(txt) + 60
    return (f'<rect x="{x - w/2:.0f}" y="{y - size*0.95:.0f}" width="{w:.0f}" height="{size*1.45:.0f}" rx="{size*0.72:.0f}" fill="{fill}" stroke="{INK}" stroke-width="4"/>'
            f'<text x="{x}" y="{y + size*0.05:.0f}" font-size="{size}" fill="{col}" text-anchor="middle">{txt}</text>')
def coin(cx, cy, r, fill="url(#gold)", mark=True):
    s = f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*0.74:.0f}" fill="none" stroke="{INK}" stroke-opacity="0.35" stroke-width="4"/>'
    if mark: s += f'<path d="M{cx-r*0.3:.0f} {cy+r*0.25:.0f} Q{cx} {cy-r*0.45:.0f} {cx+r*0.3:.0f} {cy+r*0.25:.0f}" fill="none" stroke="{INK}" stroke-opacity="0.45" stroke-width="5" stroke-linecap="round"/>'
    return s + '</g>'
def note(x, y, w, h, rot=0, mark="$"):
    return (f'<g transform="rotate({rot} {x + w/2} {y + h/2})" filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="url(#noteg)" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x + w*0.06:.0f}" y="{y + h*0.12:.0f}" width="{w*0.88:.0f}" height="{h*0.76:.0f}" rx="6" fill="none" stroke="{GREEN}" stroke-width="4"/>'
            f'<ellipse cx="{x + w/2}" cy="{y + h/2}" rx="{h*0.3:.0f}" ry="{h*0.3:.0f}" fill="#d8e8c4" stroke="{GREEN}" stroke-width="4"/>'
            + (f'<text x="{x + w/2}" y="{y + h/2 + h*0.13:.0f}" font-size="{h*0.38:.0f}" fill="{GREEN}" text-anchor="middle">{mark}</text>' if mark else "") + '</g>')
def bar(x, y, s=1.0, fill="url(#gold)"):
    w, h, t = 220 * s, 90 * s, 40 * s
    return (f'<g filter="url(#sh)"><path d="M{x} {y+h} L{x+t} {y} L{x+w-t} {y} L{x+w} {y+h} Z" fill="{fill}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x+t*1.6} {y+h*0.3} L{x+w-t*1.6} {y+h*0.3}" stroke="#fff" stroke-opacity="0.6" stroke-width="{6*s:.0f}" stroke-linecap="round"/></g>')
def arrow(x1, y1, x2, y2, curve=0, dash=False, w=8):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - curve
    return (f'<path d="M{x1} {y1} Q{mx} {my} {x2} {y2}" fill="none" stroke="{RED}" stroke-width="{w}" stroke-linecap="round"'
            + (' stroke-dasharray="2 22"' if dash else "") + ' marker-end="url(#ah)"/>')
def bowl(cx, cy, s=1.0):
    return (f'<g filter="url(#sh)"><path d="M{cx-60*s} {cy-6*s} Q{cx} {cy-70*s} {cx+60*s} {cy-6*s} Z" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{cx-70*s} {cy-8*s} L{cx+70*s} {cy-8*s} Q{cx+62*s} {cy+50*s} {cx} {cy+52*s} Q{cx-62*s} {cy+50*s} {cx-70*s} {cy-8*s} Z" fill="#a8562e" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{cx-48*s} {cy+10*s} L{cx+48*s} {cy+10*s}" stroke="{GOLD}" stroke-width="{6*s:.0f}" stroke-linecap="round"/></g>')


TIN = "url(#silver)"
def can(cx, cy, s=1.0, dent=False, open_=False):
    w, h = 150 * s, 190 * s; x, y = cx - w / 2, cy - h / 2
    g = f'<g filter="url(#sh)"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{10*s:.0f}" fill="{TIN}" stroke="{INK}" stroke-width="5"/>'
    for f in (0.25, 0.75):
        g += f'<path d="M{x:.0f} {y + h*f:.0f} L{x + w:.0f} {y + h*f:.0f}" stroke="{INK}" stroke-opacity="0.3" stroke-width="4"/>'
    g += f'<rect x="{x:.0f}" y="{y + h*0.32:.0f}" width="{w:.0f}" height="{h*0.36:.0f}" fill="#f6ead0" stroke="{INK}" stroke-width="4"/>'
    g += f'<ellipse cx="{cx:.0f}" cy="{y:.0f}" rx="{w/2:.0f}" ry="{18*s:.0f}" fill="{"#5a4a3a" if open_ else "#e8ebee"}" stroke="{INK}" stroke-width="5"/>'
    return g + '</g>'
def stick(cx, cy, s=1.0, col=INK):
    """tiny stickman icon: round white head with dot eyes"""
    r = 22 * s
    return (f'<g stroke="{col}" stroke-width="{6*s:.0f}" stroke-linecap="round" fill="none">'
            f'<path d="M{cx} {cy + r} L{cx} {cy + r + 55*s} M{cx} {cy + r + 20*s} L{cx - 26*s:.0f} {cy + r + 42*s:.0f} M{cx} {cy + r + 20*s} L{cx + 26*s:.0f} {cy + r + 42*s:.0f}'
            f' M{cx} {cy + r + 55*s:.0f} L{cx - 20*s:.0f} {cy + r + 90*s:.0f} M{cx} {cy + r + 55*s:.0f} L{cx + 20*s:.0f} {cy + r + 90*s:.0f}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r:.0f}" fill="#fff" stroke-width="{5*s:.0f}"/></g>'
            f'<circle cx="{cx - 7*s:.0f}" cy="{cy - 2*s:.0f}" r="{3.2*s:.1f}" fill="{INK}"/><circle cx="{cx + 7*s:.0f}" cy="{cy - 2*s:.0f}" r="{3.2*s:.1f}" fill="{INK}"/>')
def hammer(x, y, s=1.0, rot=-30):
    return (f'<g transform="rotate({rot} {x} {y})" filter="url(#sh)"><rect x="{x - 10*s:.0f}" y="{y:.0f}" width="{20*s:.0f}" height="{170*s:.0f}" rx="8" fill="#a8562e" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x - 55*s:.0f}" y="{y - 38*s:.0f}" width="{110*s:.0f}" height="{46*s:.0f}" rx="8" fill="#7d848c" stroke="{INK}" stroke-width="5"/></g>')
def claw(x, y, s=1.0):
    return (f'<g filter="url(#sh)"><rect x="{x - 14*s:.0f}" y="{y - 20*s:.0f}" width="{28*s:.0f}" height="{150*s:.0f}" rx="10" fill="#a8562e" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x - 10*s:.0f} {y - 20*s:.0f} L{x - 10*s:.0f} {y - 80*s:.0f} Q{x + 40*s:.0f} {y - 95*s:.0f} {x + 45*s:.0f} {y - 55*s:.0f} L{x + 15*s:.0f} {y - 60*s:.0f} L{x + 10*s:.0f} {y - 20*s:.0f} Z" fill="url(#silver)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>')
def sickle(x, y, s=1.0):
    return (f'<g filter="url(#sh)"><rect x="{x - 16*s:.0f}" y="{y:.0f}" width="{32*s:.0f}" height="{150*s:.0f}" rx="12" fill="#a8562e" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x - 8*s:.0f} {y:.0f} L{x - 8*s:.0f} {y - 110*s:.0f} L{x:.0f} {y - 170*s:.0f} L{x + 8*s:.0f} {y - 110*s:.0f} L{x + 8*s:.0f} {y:.0f} Z" fill="url(#silver)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x + 8*s:.0f} {y - 30*s:.0f} Q{x + 90*s:.0f} {y - 40*s:.0f} {x + 95*s:.0f} {y - 110*s:.0f} Q{x + 70*s:.0f} {y - 70*s:.0f} {x + 8*s:.0f} {y - 60*s:.0f} Z" fill="url(#silver)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>')
def wheel_opener(x, y, s=1.0):
    return (f'<g filter="url(#sh)"><rect x="{x - 150*s:.0f}" y="{y - 16*s:.0f}" width="{230*s:.0f}" height="{32*s:.0f}" rx="14" fill="#a8562e" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x + 95*s:.0f}" cy="{y + 20*s:.0f}" r="{40*s:.0f}" fill="url(#silver)" stroke="{INK}" stroke-width="5"/>'
            + ''.join(f'<path d="M{x + 95*s:.0f} {y + 20*s:.0f} L{x + 95*s + 40*s*__import__("math").cos(a):.0f} {y + 20*s + 40*s*__import__("math").sin(a):.0f}" stroke="{INK}" stroke-width="3"/>' for a in (0, 1.05, 2.1, 3.14, 4.19, 5.24))
            + f'<circle cx="{x + 95*s:.0f}" cy="{y + 20*s:.0f}" r="{9*s:.0f}" fill="{INK}"/></g>')
def ringpull(x, y, s=1.0):
    return (can(x, y, s) + f'<ellipse cx="{x}" cy="{y - 95*s:.0f}" rx="{38*s:.0f}" ry="{12*s:.0f}" fill="none" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="{x + 20*s:.0f}" cy="{y - 100*s:.0f}" rx="{20*s:.0f}" ry="{8*s:.0f}" fill="#fff" stroke="{INK}" stroke-width="4"/>')

# 6: almost fifty years between the can and the opener
body = f'<path d="M180 720 L1740 720" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
body += can(330, 520, 1.1) + pill(330, 820, "CAN: 1810", BLUE, 46)
body += claw(1560, 560, 1.3) + pill(1560, 820, "OPENER: 1855", RED, 46)
body += f'<path d="M470 640 Q960 520 1420 640" fill="none" stroke="{RED}" stroke-width="8" stroke-dasharray="4 22" stroke-linecap="round" marker-end="url(#ah)"/>'
body += f'<text x="960" y="520" font-size="96" fill="{RED}" text-anchor="middle" stroke="{INK}" stroke-width="5" paint-order="stroke">ALMOST 50 YEARS</text>'
page("d_gap", "THE 50-YEAR GAP", body)

# 8: teaser icons
def panel(x, inner, cap):
    return (f'<g filter="url(#sh)"><rect x="{x}" y="330" width="500" height="520" rx="30" fill="#fff8ea" stroke="{INK}" stroke-width="6"/></g>'
            + inner + pill(x + 250, 950, cap, RED, 40))
jar = (f'<rect x="270" y="430" width="260" height="340" rx="50" fill="#dff1f5" fill-opacity="0.8" stroke="{INK}" stroke-width="6"/>'
       f'<rect x="300" y="395" width="200" height="50" rx="10" fill="#c46a3a" stroke="{INK}" stroke-width="5"/>'
       f'<ellipse cx="400" cy="640" rx="95" ry="65" fill="#fff" stroke="{INK}" stroke-width="5"/>'
       + ''.join(f'<circle cx="{400 + dx}" cy="{640 + dy}" r="34" fill="#fff" stroke="{INK}" stroke-width="4"/>' for dx, dy in ((-60, -30), (0, -50), (60, -30), (70, 20), (-70, 20)))
       + f'<ellipse cx="315" cy="615" rx="34" ry="28" fill="#3a3030"/><circle cx="305" cy="608" r="5" fill="#fff"/>'
       f'<path d="M350 700 L350 745 M450 700 L450 745" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
bay = (can(960, 660, 1.3) + f'<g transform="rotate(35 960 600)" filter="url(#sh)"><path d="M950 360 L970 360 L975 590 L960 640 L945 590 Z" fill="url(#silver)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
       f'<rect x="935" y="330" width="50" height="40" rx="6" fill="#7d848c" stroke="{INK}" stroke-width="5"/></g>'
       f'<path d="M880 520 L850 490 M1040 520 L1070 490 M900 480 L890 440" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>')
boot = (f'<g filter="url(#sh)"><path d="M1440 420 L1580 420 L1580 680 Q1700 690 1720 760 L1720 790 L1440 790 Z" fill="#7a4a2a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M1440 760 L1720 760" stroke="{INK}" stroke-width="6"/></g>'
        f'<path d="M1580 420 Q1560 445 1580 470 Q1555 490 1580 515 L1610 515 L1610 420 Z" fill="#fff8ea"/>'
        f'<path d="M1580 420 Q1560 445 1580 470 Q1555 490 1580 515" fill="none" stroke="{INK}" stroke-width="5"/>')
body = panel(150, jar, "A SHEEP IN A JAR") + panel(710, bay, "BAYONET VS CAN") + panel(1270, boot, "BOOTS FOR DINNER")
page("d_teaser", "COMING UP...", body)

# 15: hunger and disease killed more than battles (qualitative)
body = f'<path d="M180 940 L1740 940" stroke="{INK}" stroke-width="8"/>'
for r in range(1):
    for c in range(3): body += stick(380 + c * 110, 780 - r * 150, 0.9)
for r in range(4):
    for c in range(6): body += stick(990 + c * 110, 780 - r * 150, 0.9, "#6a4a7a" if r % 2 else INK)
body += pill(490, 1010, "BATTLES", BLUE, 46) + pill(1265, 1010, "HUNGER &amp; DISEASE", RED, 46)
page("d_hunger", "WHAT KILLED MORE SOLDIERS?", body)

# 17: the prize
body = (f'<g transform="translate(960 640) scale(1.45) translate(-960 -760)"><g filter="url(#sh)"><path d="M760 520 Q700 860 960 900 Q1220 860 1160 520 Z" fill="#c9965a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
        f'<path d="M800 520 Q960 440 1120 520 Q960 580 800 520 Z" fill="#a8743a" stroke="{INK}" stroke-width="6"/>'
        f'<path d="M820 560 Q960 610 1100 560" fill="none" stroke="{RED}" stroke-width="14" stroke-linecap="round"/></g></g>')
body += coin(520, 820, 80) + coin(1400, 830, 72) + coin(1300, 930, 56) + coin(620, 930, 54)
# + coin(1290, 830, 62) + coin(1180, 900, 50) + coin(740, 910, 48)
body += pill(960, 1010, "12,000 FRANCS", RED, 64)
page("d_prize", "THE PRIZE", body)

# 29: why heating and sealing works
body = (f'<rect x="760" y="420" width="400" height="460" rx="60" fill="#dff1f5" fill-opacity="0.85" stroke="{INK}" stroke-width="7" filter="url(#sh)"/>'
        f'<rect x="740" y="370" width="440" height="70" rx="14" fill="{TEAL}" stroke="{INK}" stroke-width="6"/>')
import random; random.seed(4)
for k in range(9):
    x, y = 820 + random.random() * 280, 520 + random.random() * 300
    body += (f'<g opacity="0.85"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="26" ry="18" fill="#9bc96a" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{x - 8:.0f}" cy="{y - 3:.0f}" r="3" fill="{INK}"/><circle cx="{x + 8:.0f}" cy="{y - 3:.0f}" r="3" fill="{INK}"/>'
             f'<path d="M{x - 10:.0f} {y + 26:.0f} L{x + 10:.0f} {y + 6:.0f} M{x - 10:.0f} {y + 6:.0f} L{x + 10:.0f} {y + 26:.0f}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/></g>')
for k in range(4):
    x = 780 + k * 120
    body += f'<path d="M{x} 990 Q{x - 25} 960 {x} 930 Q{x + 25} 900 {x} 870 Q{x - 25} 840 {x} 810" fill="none" stroke="#e8743a" stroke-width="10" stroke-linecap="round" transform="translate(0 70)"/>'
for k in range(3):
    x = 1350 + k * 80
    body += (f'<ellipse cx="{x}" cy="{300 + k * 50}" rx="26" ry="18" fill="#9bc96a" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{x - 8}" cy="{297 + k * 50}" r="3" fill="{INK}"/><circle cx="{x + 8}" cy="{297 + k * 50}" r="3" fill="{INK}"/>')
body += pill(400, 900, "HEAT KILLS GERMS", RED, 46) + arrow(560, 960, 740, 990, curve=-30)
body += pill(1560, 620, "SEAL KEEPS", BLUE, 46) + pill(1560, 710, "THEM OUT", BLUE, 46) + arrow(1400, 600, 1200, 420, curve=40)
page("d_germs", "WHY IT WORKED", body)

# 58: preserved for nearly 140 years
body = (f'<g filter="url(#sh)"><path d="M660 420 L1260 380 L1300 880 L620 900 Z" fill="#cfeaf5" fill-opacity="0.9" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
        f'<path d="M700 470 L860 455 M720 520 L800 515 M1150 820 L1240 812" stroke="#fff" stroke-width="10" stroke-linecap="round"/></g>')
body += f'<text x="960" y="690" font-size="120" fill="{BLUE}" text-anchor="middle" stroke="{INK}" stroke-width="5" paint-order="stroke">1846</text>'
body += arrow(1330, 650, 1560, 650, w=12) + f'<text x="1700" y="690" font-size="110" fill="{RED}" text-anchor="middle" stroke="{INK}" stroke-width="5" paint-order="stroke">1984</text>'
body += pill(960, 1000, "NEARLY 140 YEARS", RED, 58)
page("d_ice", "FROZEN IN TIME", body)

# 59: lead levels
body = f'<path d="M300 900 L1640 900 M300 900 L300 330" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
body += f'<rect x="480" y="800" width="300" height="100" rx="10" fill="{BLUE}" stroke="{INK}" stroke-width="6" filter="url(#sh)"/>'
body += f'<rect x="1100" y="360" width="300" height="540" rx="10" fill="{RED}" stroke="{INK}" stroke-width="6" filter="url(#sh)"/>'
body += pill(630, 990, "NORMAL", BLUE, 48) + pill(1250, 990, "FRANKLIN CREW", RED, 48)
body += f'<text x="1250" y="330" font-size="70" fill="{RED}" text-anchor="middle" stroke="{INK}" stroke-width="4" paint-order="stroke">VERY HIGH!</text>'
page("d_lead", "LEAD LEVELS", body)

# 61: suspects
def card(x, inner, cap, rot):
    return (f'<g transform="rotate({rot} {x + 230} 640)"><g filter="url(#sh)"><rect x="{x}" y="340" width="460" height="600" rx="24" fill="#fff8ea" stroke="{INK}" stroke-width="6"/></g>'
            + inner + f'<text x="{x + 230}" y="900" font-size="50" fill="{INK}" text-anchor="middle">{cap}</text>'
            f'<text x="{x + 400}" y="440" font-size="110" fill="{RED}" text-anchor="middle" stroke="{INK}" stroke-width="4" paint-order="stroke">?</text></g>')
pipes = (f'<path d="M780 520 L960 520 Q1010 520 1010 570 L1010 760" fill="none" stroke="#7d848c" stroke-width="56" stroke-linejoin="round"/>'
         f'<path d="M780 520 L960 520 Q1010 520 1010 570 L1010 760" fill="none" stroke="{INK}" stroke-width="6" stroke-opacity="0.4"/>'
         f'<ellipse cx="1010" cy="800" rx="14" ry="22" fill="#8cc4d6" stroke="{INK}" stroke-width="4"/>')
house = (f'<g filter="url(#sh)"><path d="M1400 600 L1530 480 L1660 600 Z" fill="{RED}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<rect x="1420" y="600" width="220" height="190" fill="#e6cf9f" stroke="{INK}" stroke-width="6"/>'
         f'<rect x="1505" y="680" width="50" height="110" fill="#a8562e" stroke="{INK}" stroke-width="5"/></g>')
body = card(170, can(400, 650, 1.3), "THE CANS?", -4) + card(730, pipes, "THE WATER PIPES?", 2) + card(1290, house, "LIFE BACK HOME?", -2)
page("d_suspects", "THE SUSPECTS", body)

# 69: Warner's opener
body = f'<g transform="translate(960 720) rotate(-20) scale(2.4) translate(-960 -720)">{sickle(920, 720, 1.0)}</g>'
body += arrow(560, 400, 720, 380, curve=-30) + pill(400, 420, "PART BAYONET", BLUE, 50)
body += arrow(1300, 470, 1040, 480, curve=30) + pill(1480, 480, "PART SICKLE", RED, 50)
body += pill(960, 1000, "1858", INK, 56)
page("d_warner", "EZRA WARNER'S OPENER", body)

# 72: Lyman's rolling wheel
body = can(1080, 720, 1.8, open_=False)
body += f'<g transform="translate(1000 520) rotate(-8) scale(2.0) translate(-1000 -520)">{wheel_opener(1000, 520, 1.0)}</g>'
body += arrow(560, 760, 1110, 580, curve=60) + pill(460, 800, "ROLLING WHEEL", RED, 50)
body += pill(1080, 1010, "1870", INK, 56)
page("d_wheel", "WILLIAM LYMAN'S OPENER", body)

# 73: opener timeline
body = f'<path d="M150 820 L1770 820" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
items = [(hammer(250, 520, 0.9, -25), "1810s"), (claw(590, 610, 1.1), "1855"), (sickle(930, 690, 0.9), "1858"),
         (f'<g transform="translate(1270 600) scale(0.9) translate(-1270 -600)">{wheel_opener(1270, 600, 1.0)}</g>', "1870"), (ringpull(1620, 640, 0.9), "TODAY")]
for k, (ic, yr) in enumerate(items):
    x = 250 + k * 340
    body += ic + f'<circle cx="{x}" cy="820" r="16" fill="{RED}" stroke="{INK}" stroke-width="5"/>' + pill(x, 910, yr, RED if yr == "TODAY" else BLUE, 44)
    if k: body += arrow(x - 250, 760, x - 90, 760, w=6)
page("d_openers", "HOW WE OPENED CANS", body)
