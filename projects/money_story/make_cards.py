"""Diagram cards for the money video (no GPU). Writes cards/<id>.html; render with pipeline/render_cards.py.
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

# 61 Coins spread fast. To Greece. To Persia. To Rome.
land = (f'<path d="M140 380 Q500 300 900 360 Q1300 300 1780 380 L1780 960 L140 960 Z" fill="#e6cf9f" stroke="{INK}" stroke-width="5"/>'
        f'<path d="M260 820 Q420 640 640 700 Q760 760 860 690 Q960 620 1060 700 Q1120 760 1260 760 Q1320 860 1180 900 Q900 960 600 930 Q360 920 260 820 Z" fill="#8cc4d6" stroke="{INK}" stroke-width="5"/>'
        '')
pts = {"ROME": (560, 560), "GREECE": (930, 590), "LYDIA": (1210, 560), "PERSIA": (1580, 590)}
body = land
for nm in ("GREECE", "PERSIA", "ROME"):
    x, y = pts[nm]; c = 160 if nm == "ROME" else 110
    body += arrow(1210, 520, x + (40 if x < 1210 else -40), y - 70, curve=c, dash=True, w=10)
for nm, (x, y) in pts.items():
    body += coin(x, y, 52 if nm != "LYDIA" else 66) + pill(x, y + 120, nm, RED if nm == "LYDIA" else BLUE, 42)
body += f'<text x="1210" y="420" font-size="40" fill="{INK}" text-anchor="middle">~600 BC</text>'
page("d061", "COINS SPREAD FAST", body)

# 65 Roman silver: almost pure -> a few percent
body = ""
fills = ["#f4f6f8", "#d7dbe0", "#b7bcc2", "#9a9a94", "#7e776c", "#675c4f"]
for k, (f, pct) in enumerate(zip(fills, [0.97, 0.85, 0.6, 0.4, 0.15, 0.04])):
    x = 260 + k * 280
    body += coin(x, 430, 105, f)
    body += (f'<rect x="{x-50}" y="600" width="100" height="260" rx="14" fill="#fff8ea" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{x-44}" y="{606 + 248*(1-pct):.0f}" width="88" height="{248*pct:.0f}" rx="10" fill="url(#silver)"/>')
body += pill(260, 940, "ALMOST PURE", BLUE, 40) + pill(1660, 940, "A FEW %", RED, 40)
body += arrow(470, 940, 1460, 940, w=8)
body += f'<text x="960" y="905" font-size="38" fill="{INK}" text-anchor="middle">A COUPLE OF HUNDRED YEARS</text>'
body += f'<text x="1800" y="740" font-size="40" fill="#7a5a3a" text-anchor="end" transform="rotate(-90 1800 740)">SILVER</text>'
page("d065", "SILVER IN ROMAN COINS", body)

# 75 Print too much -> every note buys less (inflation)
body = (note(230, 330, 300, 150, -4) + f'<text x="380" y="560" font-size="46" fill="{INK}" text-anchor="middle">1 NOTE BUYS</text>'
        + "".join(bowl(200 + (k % 3) * 160, 660 + (k // 3) * 150, 0.95) for k in range(6)))
body += arrow(760, 600, 1080, 600, w=12) + f'<text x="920" y="540" font-size="44" fill="{RED}" text-anchor="middle">PRINT MORE</text>'
body += "".join(note(1200 + k * 26, 260 + k * 22, 300, 150, k * 3 - 6, "") for k in range(5))
body += f'<text x="1420" y="610" font-size="46" fill="{INK}" text-anchor="middle">1 NOTE BUYS</text>' + bowl(1420, 720, 0.95)
body += pill(960, 930, "THAT'S INFLATION", RED, 56)
page("d075", "PRINT TOO MUCH...", body)

# 80/81 A banknote was a promise -> the gold standard
def promise(cid, stamp):
    body = note(220, 420, 460, 230, -3)
    body += arrow(740, 500, 1100, 500, w=12) + arrow(1100, 590, 740, 590, w=12)
    body += f'<text x="920" y="450" font-size="44" fill="{INK}" text-anchor="middle">SWAP AT THE BANK</text>'
    body += bar(1200, 470, 1.25) + bar(1400, 470, 1.25, "url(#silver)") + bar(1300, 360, 1.25)
    body += f'<text x="1490" y="660" font-size="46" fill="{INK}" text-anchor="middle">REAL GOLD OR SILVER</text>'
    if stamp:
        body += (f'<g transform="rotate(-8 960 860)"><rect x="560" y="790" width="800" height="140" rx="20" fill="none" stroke="{RED}" stroke-width="12"/>'
                 f'<text x="960" y="890" font-size="86" fill="{RED}" text-anchor="middle">THE GOLD STANDARD</text></g>')
    page(cid, "A BANKNOTE = A PROMISE", body)
promise("d080", False); promise("d081", True)

# 82 1971: the dollar-gold link ends
body = note(200, 430, 440, 220, -3)
body += "".join(f'<ellipse cx="{700 + k*70}" cy="540" rx="40" ry="24" fill="none" stroke="#8a8f96" stroke-width="12"/>' for k in range(4))
body += "".join(f'<ellipse cx="{1080 + k*70}" cy="540" rx="40" ry="24" fill="none" stroke="#8a8f96" stroke-width="12"/>' for k in range(3))
body += (f'<path d="M985 470 L1010 520 L975 545 L1005 610" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<g fill="{GOLD}" stroke="{INK}" stroke-width="3"><path d="M940 440 l16 -40 l10 44 Z"/><path d="M1040 640 l22 34 l-36 -6 Z"/></g>')
body += bar(1330, 490, 1.6)
body += f'<text x="960" y="860" font-size="180" fill="{RED}" text-anchor="middle" stroke="{INK}" stroke-width="6">1971</text>'
page("d082", "THE DOLLAR LEAVES GOLD", body)

# 85 Germany 1923: prices soar, paid twice a day
body = (f'<line x1="200" y1="900" x2="1100" y2="900" stroke="{INK}" stroke-width="6"/><line x1="200" y1="900" x2="200" y2="300" stroke="{INK}" stroke-width="6"/>'
        f'<path d="M210 880 Q700 870 860 760 Q1000 640 1060 320" fill="none" stroke="{RED}" stroke-width="14" stroke-linecap="round" marker-end="url(#ah)"/>'
        f'<text x="230" y="350" font-size="46" fill="{INK}">PRICES</text>'
        f'<text x="200" y="960" font-size="40" fill="#7a5a3a">JAN 1923</text><text x="1100" y="960" font-size="40" fill="#7a5a3a" text-anchor="end">NOV 1923</text>')
for k, x in enumerate((1290, 1560)):
    body += (f'<g filter="url(#sh)" transform="rotate({-5 + 10*k} {x+110} 560)"><rect x="{x}" y="480" width="220" height="150" rx="10" fill="#f0dcae" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M{x} 480 L{x+110} 570 L{x+220} 480" fill="none" stroke="{INK}" stroke-width="5"/></g>')
body += pill(1520, 760, "PAID TWICE A DAY", RED, 50) + f'<text x="1520" y="440" font-size="44" fill="{INK}" text-anchor="middle">WAGES</text>'
page("d085", "GERMANY, 1923", body)

# 86 Zimbabwe 2009: 100 trillion dollar note
body = (f'<g filter="url(#sh)" transform="rotate(-3 960 560)"><rect x="300" y="330" width="1320" height="520" rx="24" fill="#f3d9b0" stroke="{INK}" stroke-width="6"/>'
        f'<rect x="340" y="370" width="1240" height="440" rx="14" fill="none" stroke="#b5651d" stroke-width="5"/>'
        f'<circle cx="520" cy="590" r="120" fill="#f8e7c8" stroke="#b5651d" stroke-width="5"/>'
        f'<text x="1520" y="520" font-size="120" fill="#8a3b12" text-anchor="end">100 000 000</text>'
        f'<text x="1520" y="650" font-size="120" fill="#8a3b12" text-anchor="end">000 000</text>'
        f'<text x="1520" y="760" font-size="64" fill="#8a3b12" text-anchor="end">DOLLARS</text></g>')
body += pill(960, 960, "WITHIN WEEKS: ALMOST WORTHLESS", RED, 48)
page("d086", "ZIMBABWE, 2009", body)

# 89 Fish. Shells. Stones. Paper.
fish = (f'<g filter="url(#sh)"><rect x="170" y="440" width="300" height="190" rx="22" fill="#cfe3ea" stroke="{INK}" stroke-width="5"/>'
        f'<path d="M220 535 Q300 470 390 535 Q300 600 220 535 Z" fill="#8aa6b8" stroke="{INK}" stroke-width="4"/><path d="M390 535 L440 495 L440 575 Z" fill="#8aa6b8" stroke="{INK}" stroke-width="4"/><circle cx="255" cy="525" r="7" fill="{INK}"/></g>')
shell = (f'<g filter="url(#sh)"><ellipse cx="760" cy="535" rx="110" ry="80" fill="#fbf6ec" stroke="{INK}" stroke-width="5"/>'
         f'<path d="M660 540 Q760 520 860 540" fill="none" stroke="{INK}" stroke-width="6"/>' + "".join(f'<line x1="{690+k*24}" y1="528" x2="{686+k*24}" y2="552" stroke="{INK}" stroke-width="3"/>' for k in range(7)) + '</g>')
stone = (f'<g filter="url(#sh)"><circle cx="1160" cy="535" r="120" fill="#9b9a93" stroke="{INK}" stroke-width="5"/><circle cx="1160" cy="535" r="34" fill="#f3e3c3" stroke="{INK}" stroke-width="5"/></g>')
body = fish + shell + stone + note(1440, 455, 320, 160, 4)
for x, t in ((320, "FISH"), (760, "SHELLS"), (1160, "STONES"), (1600, "PAPER")):
    body += f'<text x="{x}" y="740" font-size="56" fill="{INK}" text-anchor="middle">{t}</text>'
body += pill(960, 900, "ANYTHING ENOUGH PEOPLE AGREE ON", BLUE, 52)
page("d089", "WHAT IS MONEY?", body)

# 94/95 UK: notes and coins ~3% of all money; the rest is numbers in bank computers
import random; DIG = [random.Random(7 + i).randint(0, 9) for i in range(100)]
def grid(cid, hi_cash):
    body = ""
    for k in range(100):
        r, c = divmod(k, 20); x, y = 330 + c * 64, 300 + r * 64
        cash = k < 3
        fill = "url(#gold)" if cash else TEAL
        op = 1 if (cash == hi_cash) else 0.25
        body += f'<rect x="{x}" y="{y}" width="54" height="54" rx="10" fill="{fill}" stroke="{INK}" stroke-width="3" opacity="{op}"/>'
        if not cash: body += f'<text x="{x+27}" y="{y+40}" font-size="30" fill="#e8fff7" text-anchor="middle" opacity="{op}">{DIG[k]}</text>'
    if hi_cash: body += pill(560, 800, "~3% NOTES &amp; COINS", RED, 56) + arrow(250, 730, 316, 340, w=8)
    else: body += pill(960, 800, "THE REST: NUMBERS IN BANK COMPUTERS", TEAL, 52)
    body += f'<text x="1590" y="670" font-size="40" fill="#7a5a3a" text-anchor="end">= ALL MONEY IN THE UK</text>'
    page(cid, "HOW MUCH MONEY IS CASH?", body)
grid("d094", True); grid("d095", False)

# 100/101 10,000 bitcoins for two pizzas
def pizza(cx, cy, r):
    return (f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#e6a85a" stroke="{INK}" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="{r*0.82:.0f}" fill="#f2c94c"/>'
            + "".join(f'<circle cx="{cx + r*0.5*__import__("math").cos(a):.0f}" cy="{cy + r*0.5*__import__("math").sin(a):.0f}" r="{r*0.13:.0f}" fill="{RED}"/>' for a in (0.3, 1.5, 2.6, 3.8, 5.0))
            + f'<circle cx="{cx}" cy="{cy}" r="{r*0.13:.0f}" fill="{RED}"/></g>')
btc = lambda cx, cy, r: coin(cx, cy, r, "url(#gold)", False) + f'<text x="{cx}" y="{cy + r*0.36:.0f}" font-size="{r*1.05:.0f}" fill="#8a5a10" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold">₿</text>'
body = "".join(btc(260 + (k % 4) * 95, 440 + (k // 4) * 95 + (k % 2) * 20, 60) for k in range(12))
body += pill(410, 820, "10,000 BITCOINS", GOLD, 50, INK) + arrow(720, 580, 1060, 580, w=12) + f'<text x="890" y="530" font-size="44" fill="{INK}" text-anchor="middle">FLORIDA, 2010</text>'
body += pizza(1290, 560, 150) + pizza(1600, 600, 150) + pill(1450, 820, "2 PIZZAS", RED, 50)
page("d100", "A VERY FAMOUS ORDER", body)
body = (f'<rect x="420" y="820" width="260" height="30" rx="6" fill="{GOLD}" stroke="{INK}" stroke-width="5"/>'
        f'<text x="550" y="910" font-size="48" fill="{INK}" text-anchor="middle">2010</text>'
        f'<text x="550" y="780" font-size="40" fill="#7a5a3a" text-anchor="middle">2 PIZZAS</text>'
        f'<rect x="1100" y="290" width="260" height="560" rx="10" fill="url(#gold)" stroke="{INK}" stroke-width="5" filter="url(#sh)"/>'
        f'<text x="1230" y="910" font-size="48" fill="{INK}" text-anchor="middle">YEARS LATER</text>')
body += arrow(720, 800, 1060, 400, curve=80, w=12) + pill(1230, 250, "HUNDREDS OF MILLIONS OF $", RED, 46)
page("d101", "SAME 10,000 BITCOINS", body)

# 107 5,000 years: clay, shells, stones, gold, paper... a number on a screen
body = f'<line x1="170" y1="560" x2="1750" y2="560" stroke="{INK}" stroke-width="8" stroke-dasharray="2 20" stroke-linecap="round"/>'
items = []
xs = [250, 520, 790, 1060, 1330, 1640]
body += (f'<g filter="url(#sh)"><rect x="180" y="470" width="140" height="180" rx="16" fill="#b9825a" stroke="{INK}" stroke-width="5"/>'
         + "".join(f'<path d="M{205+c*34} {505+r*40} l12 10 l-12 10" fill="none" stroke="#6b4428" stroke-width="5"/>' for r in range(3) for c in range(3)) + '</g>')
body += f'<g transform="translate(-240 25) scale(1)">{shell}</g>'.replace("translate(-240 25)", "translate(-240 25)")
body += f'<g transform="translate(-370 25) scale(1)">{stone}</g>'
body += coin(1060, 560, 95)
body += note(1200, 490, 260, 140, -4)
body += (f'<g filter="url(#sh)"><rect x="1560" y="400" width="170" height="310" rx="26" fill="{INK}"/><rect x="1574" y="430" width="142" height="250" rx="10" fill="#e8fff7"/>'
         f'<text x="1645" y="580" font-size="56" fill="{TEAL}" text-anchor="middle">8.99</text></g>')
for x, t in zip(xs, ["CLAY", "SHELLS", "STONES", "GOLD", "PAPER", "A NUMBER"]):
    body += f'<text x="{x}" y="800" font-size="50" fill="{INK}" text-anchor="middle">{t}</text>'
body += pill(960, 930, "5,000 YEARS OF MONEY", RED, 52)
page("d107", "FROM CLAY TO A SCREEN", body)
print("cards written to", D)

# ======================= set 2: lines with no clean Qwen frame (strict clean-only edit) =======================
import math
def tablet(x, y, w, h, rot=0, glow=False, marks=True):
    s = f'<g transform="rotate({rot} {x+w/2} {y+h/2})" filter="url(#sh)">'
    if glow: s += f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w*0.95:.0f}" ry="{h*0.8:.0f}" fill="{GOLD}" opacity="0.25"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w,h)*0.12:.0f}" fill="#c08a5c" stroke="{INK}" stroke-width="5"/>'
    if marks:
        for r in range(int(h // 46)):
            for c in range(int((w - 30) // 40)):
                xx, yy = x + 24 + c * 40, y + 26 + r * 46
                s += f'<path d="M{xx} {yy} l14 10 l-14 10 M{xx+16} {yy+4} l0 14" fill="none" stroke="#7a4e2c" stroke-width="4" stroke-linecap="round"/>'
    return s + '</g>'
def goat(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)"><ellipse cx="0" cy="0" rx="90" ry="52" fill="#fbf6ec" stroke="{INK}" stroke-width="5"/>'
            f'<g stroke="{INK}" stroke-width="10" stroke-linecap="round"><line x1="-55" y1="40" x2="-58" y2="105"/><line x1="-25" y1="45" x2="-24" y2="108"/><line x1="30" y1="45" x2="32" y2="108"/><line x1="58" y1="38" x2="60" y2="104"/></g>'
            f'<ellipse cx="102" cy="-48" rx="40" ry="30" fill="#fbf6ec" stroke="{INK}" stroke-width="5"/><path d="M88 -72 Q70 -110 100 -118 M110 -74 Q104 -112 132 -112" fill="none" stroke="#8a6a4a" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="112" cy="-52" r="6" fill="{INK}"/><path d="M128 -26 l6 26 l-14 -14" fill="#d9cdb8" stroke="{INK}" stroke-width="3"/></g>')
def shoe(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)"><path d="M-80 20 L-80 -40 Q-40 -50 -20 -20 Q30 -10 80 0 Q95 20 80 30 L-80 30 Z" fill="#8a5a3a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-82 28 L84 28" stroke="{INK}" stroke-width="10"/><path d="M-40 -30 L-10 -20 M-34 -16 L-4 -8" stroke="#f3e3c3" stroke-width="4"/></g>')
def scale_(cx, cy, tilt=0, left="", right=""):
    a = math.radians(tilt); dx, dy = 260 * math.cos(a), 260 * math.sin(a)
    lx, ly, rx, ry = cx - dx, cy - 150 - dy, cx + dx, cy - 150 + dy
    s = (f'<g filter="url(#sh)"><rect x="{cx-14}" y="{cy-150}" width="28" height="330" fill="#a8741c" stroke="{INK}" stroke-width="4"/>'
         f'<rect x="{cx-120}" y="{cy+170}" width="240" height="30" rx="10" fill="#a8741c" stroke="{INK}" stroke-width="4"/>'
         f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="#a8741c" stroke-width="16" stroke-linecap="round"/><circle cx="{cx}" cy="{cy-150}" r="16" fill="{GOLD}" stroke="{INK}" stroke-width="4"/>')
    for px, py, item in ((lx, ly, left), (rx, ry, right)):
        s += (f'<line x1="{px}" y1="{py}" x2="{px-80}" y2="{py+120}" stroke="{INK}" stroke-width="3"/><line x1="{px}" y1="{py}" x2="{px+80}" y2="{py+120}" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{px-100} {py+120} Q{px} {py+170} {px+100} {py+120} Z" fill="#c9a24a" stroke="{INK}" stroke-width="4"/>{item.replace("PX", str(px)).replace("PY", str(py))}')
    return s + '</g>'
def waves(y, col="#3a6ea5", amp=26):
    d = f"M0 {y} " + " ".join(f"Q{x+60} {y-amp} {x+120} {y} T{x+240} {y}" for x in range(0, 1920, 240))
    return f'<path d="{d} L1920 1080 L0 1080 Z" fill="{col}" stroke="{INK}" stroke-width="5"/>'
def phone(x, y, s=1.0, screen=""):
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)"><rect x="-85" y="-160" width="170" height="320" rx="26" fill="{INK}"/>'
            f'<rect x="-71" y="-130" width="142" height="260" rx="10" fill="#e8fff7"/>{screen}</g>')
def tick(cx, cy, r, col=GREEN):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="5"/><path d="M{cx-r*0.45:.0f} {cy} l{r*0.3:.0f} {r*0.32:.0f} l{r*0.6:.0f} {-r*0.62:.0f}" fill="none" stroke="#fff" stroke-width="{r*0.2:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(cx, cy, r):
    return f'<path d="M{cx-r} {cy-r} L{cx+r} {cy+r} M{cx+r} {cy-r} L{cx-r} {cy+r}" stroke="{RED}" stroke-width="22" stroke-linecap="round"/>'
def rai(cx, cy, r, tilt=0):
    return (f'<g transform="rotate({tilt} {cx} {cy})" filter="url(#sh)"><ellipse cx="{cx}" cy="{cy+r*0.12:.0f}" rx="{r}" ry="{r}" fill="#7e7c75" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#a3a199" stroke="{INK}" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="{r*0.26:.0f}" fill="#5f5d57" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{cx-r*0.6:.0f} {cy-r*0.5:.0f} q{r*0.2:.0f} {r*0.1:.0f} {r*0.3:.0f} {r*0.3:.0f}" stroke="{INK}" stroke-opacity="0.4" stroke-width="4" fill="none"/></g>')
def fishpack(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)"><rect x="-150" y="-95" width="300" height="190" rx="22" fill="#cfe3ea" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-100 0 Q-20 -65 70 0 Q-20 65 -100 0 Z" fill="#8aa6b8" stroke="{INK}" stroke-width="4"/><path d="M70 0 L120 -40 L120 40 Z" fill="#8aa6b8" stroke="{INK}" stroke-width="4"/><circle cx="-65" cy="-10" r="7" fill="{INK}"/></g>')
def crown(cx, cy, s=1.0):
    return (f'<g transform="translate({cx} {cy}) scale({s})" filter="url(#sh)"><path d="M-80 40 L-90 -40 L-45 0 L0 -60 L45 0 L90 -40 L80 40 Z" fill="url(#gold)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="10" r="12" fill="{RED}" stroke="{INK}" stroke-width="3"/></g>')
def lion(cx, cy, r, col="#8a5a10"):
    rays = "".join(f'<path d="M{cx + r*0.55*math.cos(t):.0f} {cy + r*0.55*math.sin(t):.0f} L{cx + r*0.9*math.cos(t+0.2):.0f} {cy + r*0.9*math.sin(t+0.2):.0f}" stroke="{col}" stroke-width="{r*0.09:.0f}" stroke-linecap="round"/>' for t in [k*math.pi/8 for k in range(16)])
    ears = "".join(f'<circle cx="{cx + sx*r*0.36:.0f}" cy="{cy - r*0.38:.0f}" r="{r*0.13:.0f}" fill="none" stroke="{col}" stroke-width="{r*0.07:.0f}"/>' for sx in (-1, 1))
    muzzle = (f'<ellipse cx="{cx}" cy="{cy + r*0.2:.0f}" rx="{r*0.2:.0f}" ry="{r*0.14:.0f}" fill="none" stroke="{col}" stroke-width="{r*0.06:.0f}"/>'
              f'<path d="M{cx - r*0.08:.0f} {cy + r*0.08:.0f} L{cx + r*0.08:.0f} {cy + r*0.08:.0f} L{cx} {cy + r*0.17:.0f} Z" fill="{col}"/>')
    return (rays + ears + muzzle + f'<circle cx="{cx}" cy="{cy}" r="{r*0.5:.0f}" fill="none" stroke="{col}" stroke-width="{r*0.08:.0f}"/>'
            f'<circle cx="{cx-r*0.18:.0f}" cy="{cy-r*0.08:.0f}" r="{r*0.06:.0f}" fill="{col}"/><circle cx="{cx+r*0.18:.0f}" cy="{cy-r*0.08:.0f}" r="{r*0.06:.0f}" fill="{col}"/>'
            '')
def lump(cx, cy, r, fill="url(#gold)", stamp=False):
    s = f'<g filter="url(#sh)"><path d="M{cx-r} {cy} Q{cx-r*0.9} {cy-r*0.9} {cx} {cy-r*0.85} Q{cx+r*1.05} {cy-r*0.8} {cx+r} {cy+r*0.1} Q{cx+r*0.8} {cy+r*0.85} {cx} {cy+r*0.8} Q{cx-r*0.95} {cy+r*0.75} {cx-r} {cy} Z" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
    if stamp: s += lion(cx, cy, r * 0.75)
    return s + '</g>'
def card_(x, y, w, h, col=BLUE, rot=0):
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})" filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h*0.1:.0f}" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x+w*0.1:.0f}" y="{y+h*0.3:.0f}" width="{w*0.18:.0f}" height="{h*0.22:.0f}" rx="6" fill="url(#gold)" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{x+w*0.1:.0f}" y="{y+h*0.68:.0f}" width="{w*0.6:.0f}" height="{h*0.07:.0f}" rx="4" fill="#fff" opacity="0.7"/></g>')
def sack(cx, cy, s=1.0, mark=""):
    return (f'<g transform="translate({cx} {cy}) scale({s})" filter="url(#sh)"><path d="M-30 -110 Q0 -125 30 -110 L20 -90 Q120 -40 110 60 Q100 120 0 120 Q-100 120 -110 60 Q-120 -40 -20 -90 Z" fill="#c9a06a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-28 -92 Q0 -80 28 -92" stroke="{INK}" stroke-width="6" fill="none"/>'
            + (f'<text x="0" y="50" font-size="70" fill="#7a4e2c" text-anchor="middle">{mark}</text>' if mark else "") + '</g>')
def coinstring(x, y, n, vertical=True, r=22):
    s = f'<line x1="{x}" y1="{y}" x2="{x if vertical else x + n*2*r}" y2="{y + n*2*r if vertical else y}" stroke="#7a4e2c" stroke-width="4"/>'
    for k in range(n):
        cx, cy = (x, y + r + k * 2 * r) if vertical else (x + r + k * 2 * r, y)
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#6f6a62" stroke="{INK}" stroke-width="3"/><rect x="{cx-6}" y="{cy-6}" width="12" height="12" fill="#f3e3c3" stroke="{INK}" stroke-width="2"/>'
    return s

# 7 from goats to numbers on a screen
page("d007", "FROM GOATS... TO NUMBERS", goat(420, 560, 1.3) + arrow(720, 560, 1160, 560, curve=60, w=12)
     + phone(1420, 560, 1.15, f'<text x="0" y="20" font-size="60" fill="{TEAL}" text-anchor="middle">8.99</text>') + pill(960, 900, "HOW DID WE GET HERE?", RED, 54))
# 10 teaser: stones at the bottom of the ocean / pizzas worth millions
sea = f'<rect x="0" y="0" width="1920" height="1080" fill="#7fb7c9"/>' + "".join(f'<path d="M{x} 0 L{x+120} 0 L{x+40} 1080 L{x-80} 1080 Z" fill="#fff" opacity="0.10"/>' for x in (300, 900, 1500))
seafloor = f'<path d="M0 820 Q480 770 960 810 Q1440 850 1920 800 L1920 1080 L0 1080 Z" fill="#e6cf9f" stroke="{INK}" stroke-width="5"/>'
fishies = "".join(f'<g transform="translate({x} {y}) scale({sc})"><path d="M-40 0 Q0 -26 40 0 Q0 26 -40 0 Z" fill="{c}" stroke="{INK}" stroke-width="4"/><path d="M40 0 L64 -18 L64 18 Z" fill="{c}" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="-4" r="4" fill="{INK}"/></g>' for x, y, sc, c in ((300, 400, 1.2, "#e9b44c"), (1550, 330, 1.0, "#3a6ea5"), (1650, 560, 0.8, "#d1495b")))
def seastone(cid, title):
    body = sea + seafloor + fishies + rai(960, 640, 230, -8)
    svg_title_fix = title
    page(cid, svg_title_fix, body, tcol="#ffffff")
seastone("d010s", "A STONE AT THE BOTTOM OF THE SEA")
page("d010p", "PIZZAS WORTH MILLIONS?", pizza(700, 560, 190) + pizza(1180, 600, 190)
     + "".join(coin(560 + k * 160, 830 - (k % 2) * 30, 50) for k in range(6)) + pill(960, 300, "HUNDREDS OF MILLIONS OF $", RED, 50))
# 16 has shoes AND wants a goat
body = (f'<circle cx="960" cy="560" r="220" fill="#fff8ea" stroke="{INK}" stroke-width="6" stroke-dasharray="14 12"/>'
        f'<text x="960" y="620" font-size="200" fill="{RED}" text-anchor="middle">?</text>'
        + shoe(380, 520, 1.6) + f'<text x="380" y="700" font-size="50" fill="{INK}" text-anchor="middle">HAS SHOES</text>'
        + goat(1500, 500, 1.0) + f'<text x="1530" y="700" font-size="50" fill="{INK}" text-anchor="middle">WANTS A GOAT</text>'
        + pill(960, 950, "GOOD LUCK FINDING THEM", BLUE, 46))
page("d016", "YOU NEED SOMEONE WHO...", body)
# 20 Not one.
body = (f'<g filter="url(#sh)"><circle cx="840" cy="540" r="190" fill="#e8f4f8" stroke="{INK}" stroke-width="16"/><line x1="975" y1="675" x2="1180" y2="880" stroke="{INK}" stroke-width="40" stroke-linecap="round"/></g>'
        f'<text x="840" y="630" font-size="260" fill="{RED}" text-anchor="middle">0</text>' + pill(1420, 420, "BARTER ECONOMIES FOUND", RED, 48))
page("d020", "NOT ONE.", body)
# 31 a shekel was a weight: about 8 g of silver
silverpile = '<g>' + "".join(f'<ellipse cx="{{X}}" cy="{{Y}}" rx="22" ry="12" fill="url(#silver)" stroke="{INK}" stroke-width="3"/>'.replace("{X}", f"PX+{dx}").replace("{Y}", f"PY+{dy}") for dx, dy in ((-40, 108), (0, 108), (40, 108), (-20, 92), (20, 92), (0, 78))) + '</g>'
def pile(px, py):
    return "".join(f'<ellipse cx="{px+dx}" cy="{py+dy}" rx="22" ry="12" fill="url(#silver)" stroke="{INK}" stroke-width="3"/>' for dx, dy in ((-40, 108), (0, 108), (40, 108), (-20, 92), (20, 92), (0, 78)))
sc = scale_(960, 520, 0)
lx, ly, rx, ry = 700, 370, 1220, 370
body = sc + pile(lx, ly) + f'<rect x="{rx-50}" y="{ry+52}" width="100" height="60" rx="10" fill="#6f6a62" stroke="{INK}" stroke-width="4"/>'
body += pill(700, 640, "SILVER", BLUE, 42) + pill(1220, 640, "8 g WEIGHT", BLUE, 42) + pill(960, 950, "1 SHEKEL = A WEIGHT, NOT A COIN", RED, 48)
page("d031", "WHAT WAS A SHEKEL?", body)
# 32 debt kept piling up
body = "".join(tablet(820 + (k % 2) * 30 - 15, 830 - k * 70, 280, 64, (k % 3 - 1) * 3, marks=False) for k in range(9))
body += arrow(1300, 860, 1300, 300, w=14) + pill(1560, 560, "DEBT", RED, 60) + pill(960, 960, "IT KEPT PILING UP", BLUE, 48)
page("d032", "ONE BIG PROBLEM", body)
# 34 a clean slate: the king cancels all debts
body = crown(960, 330, 1.2) + "".join(tablet(380 + k * 300, 470, 230, 300, (k - 2) * 4) for k in range(5))
body += "".join(cross(495 + k * 300, 620, 70) for k in range(5)) + pill(960, 940, "A CLEAN SLATE", RED, 64)
page("d034", "ALL DEBTS CANCELLED", body)
# 36 amargi: one of the earliest written words for freedom
body = tablet(760, 330, 400, 460, glow=True) + pill(960, 900, "“AMARGI” = FREEDOM", RED, 60)
body += f'<text x="960" y="290" font-size="44" fill="#7a5a3a" text-anchor="middle">ONE OF THE EARLIEST WRITTEN WORDS FOR IT</text>'
page("d036", "THE WORD FOR FREEDOM", body)
# 38 like shells
def cowrie(cx, cy, s=1.0, rot=0):
    return (f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s})" filter="url(#sh)"><ellipse cx="0" cy="0" rx="120" ry="82" fill="#fbf6ec" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="-20" cy="-25" rx="60" ry="22" fill="#fff" opacity="0.7"/><path d="M-95 12 Q0 -2 95 12" fill="none" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<line x1="{-70+k*20}" y1="2" x2="{-74+k*20}" y2="24" stroke="{INK}" stroke-width="4"/>' for k in range(8)) + '</g>')
page("d038", "LIKE SHELLS", cowrie(620, 560, 1.4, -12) + cowrie(1060, 520, 1.1, 18) + cowrie(1400, 640, 1.25, -4) + cowrie(880, 760, 0.9, 30)
     + pill(960, 950, "COWRIE SHELLS", BLUE, 52))
# 40 shells as money across Asia, Africa and the Indian Ocean (schematic, not to scale)
body = (f'<rect x="140" y="300" width="1640" height="620" rx="30" fill="#8cc4d6" stroke="{INK}" stroke-width="5"/>'
        f'<path d="M260 330 Q520 300 640 420 Q700 560 640 700 Q560 880 440 880 Q330 760 300 620 Q240 480 260 330 Z" fill="#e6cf9f" stroke="{INK}" stroke-width="5"/>'
        f'<path d="M760 320 Q1200 300 1700 340 L1700 560 Q1500 600 1380 560 Q1300 700 1220 600 Q1100 520 1000 640 Q930 520 820 470 Q740 400 760 320 Z" fill="#e6cf9f" stroke="{INK}" stroke-width="5"/>')
for (x, y), nm in (((440, 560), "AFRICA"), ((1240, 430), "ASIA"), ((960, 780), "INDIAN OCEAN")):
    body += cowrie(x, y - 10, 0.45) + f'<text x="{x}" y="{y + 75}" font-size="44" fill="{INK}" text-anchor="middle">{nm}</text>'
body += arrow(620, 520, 1080, 450, curve=60, dash=True, w=9) + arrow(1150, 520, 1000, 720, curve=-40, dash=True, w=9)
page("d040", "SHELL MONEY TRAVELLED FAR", body)
# 43 Yap, a tiny island in the Pacific
body = (f'<rect x="140" y="270" width="1640" height="660" rx="30" fill="#3a7fb0" stroke="{INK}" stroke-width="5"/>'
        + "".join(f'<path d="M{x} {y} q20 -12 40 0 t40 0" fill="none" stroke="#fff" stroke-opacity="0.45" stroke-width="4"/>' for x, y in ((300, 400), (520, 760), (1400, 380), (1560, 800), (900, 860), (1200, 520)))
        + f'<ellipse cx="960" cy="590" rx="120" ry="70" fill="#7fc8b0" stroke="{INK}" stroke-width="5"/><ellipse cx="960" cy="585" rx="70" ry="38" fill="#7bb662" stroke="{INK}" stroke-width="4"/>'
        + f'<circle cx="960" cy="590" r="190" fill="none" stroke="{RED}" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round"/>'
        + pill(960, 400, "YAP", RED, 56) + f'<text x="1720" y="900" font-size="44" fill="#e8f4f8" text-anchor="end">PACIFIC OCEAN</text>')
page("d043", "A TINY ISLAND...", body)
# 45 heavier than a car
car = (f'<g filter="url(#sh)"><path d="M1180 500 L1230 430 L1420 430 L1480 500 L1540 505 Q1560 540 1540 560 L1170 560 Q1150 540 1180 500 Z" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
       f'<path d="M1250 440 L1310 440 L1310 495 L1220 495 Z M1330 440 L1405 440 L1450 495 L1330 495 Z" fill="#cfe3ea" stroke="{INK}" stroke-width="4"/>'
       f'<circle cx="1250" cy="565" r="34" fill="{INK}"/><circle cx="1470" cy="565" r="34" fill="{INK}"/></g>')
body = (f'<g transform="rotate(-10 960 700)"><rect x="300" y="680" width="1320" height="34" rx="10" fill="#8a5a3a" stroke="{INK}" stroke-width="5"/></g>'
        f'<path d="M960 720 L880 900 L1040 900 Z" fill="#6f6a62" stroke="{INK}" stroke-width="5"/>' + rai(560, 640, 170, -10)
        + f'<g transform="rotate(-10 960 700) translate(0 110)">{car}</g>' + pill(560, 960, "STONE: ~4 TONNES", BLUE, 44) + pill(1380, 960, "A CAR", RED, 44))
page("d045", "HEAVIER THAN A CAR", body)
# 49 one stone sank on the way home
raft = (f'<rect x="620" y="590" width="660" height="44" rx="10" fill="#c9a06a" stroke="{INK}" stroke-width="5"/>'
        + "".join(f'<line x1="{680 + k*60}" y1="592" x2="{680 + k*60}" y2="632" stroke="{INK}" stroke-width="3"/>' for k in range(10)))
body = (f'<rect width="1920" height="1080" fill="#5b6b86"/><path d="M0 0 L1920 0 L1920 300 Q960 380 0 300 Z" fill="#3b4660"/>'
        f'<path d="M1300 180 l-60 120 l50 0 l-70 130" fill="none" stroke="#ffe29a" stroke-width="10" stroke-linejoin="round"/>'
        + f'<g transform="rotate(14 1000 610)">{raft}</g>' + rai(1220, 600, 150, 30) + waves(650, "#2f5d8a", 40) + waves(760, "#244b73", 30)
        + f'<path d="M1180 680 q20 -30 40 0 M1260 700 q16 -24 32 0" stroke="#fff" stroke-width="6" fill="none"/>')
page("d049", "ON THE WAY HOME...", body, tcol="#ffffff")
# 54 Lydia, ~600 BC (schematic map)
body = land + coin(1460, 560, 70) + pill(1460, 690, "LYDIA", RED, 50)
body += f'<text x="1460" y="770" font-size="40" fill="#7a5a3a" text-anchor="middle">(MODERN TURKEY)</text>' + pill(1460, 420, "~600 BC", BLUE, 46)
page("d054", "A KINGDOM CALLED LYDIA", body)
# 55 electrum lumps stamped with a lion's head
body = (lump(480, 520, 150, "url(#gold)") + f'<text x="480" y="760" font-size="46" fill="{INK}" text-anchor="middle">GOLD</text>'
        + f'<text x="720" y="545" font-size="90" fill="{INK}" text-anchor="middle">+</text>'
        + lump(960, 520, 150, "url(#silver)") + f'<text x="960" y="760" font-size="46" fill="{INK}" text-anchor="middle">SILVER</text>'
        + arrow(1160, 520, 1290, 520, w=12) + lump(1500, 520, 170, "#e3cf8a", True)
        + f'<text x="1500" y="760" font-size="46" fill="{INK}" text-anchor="middle">LION STAMP</text>' + pill(960, 930, "ELECTRUM", RED, 60))
page("d055", "STAMPED METAL", body)
# 56 the stamp = the king's promise, no weighing needed
body = (lump(620, 540, 190, "#e3cf8a", True) + crown(620, 290, 0.9) + f'<g transform="translate(250 0)">{scale_(1100, 560, 0)}</g>'
        + f'<circle cx="1350" cy="560" r="280" fill="none" stroke="{RED}" stroke-width="22"/><line x1="1150" y1="760" x2="1550" y2="360" stroke="{RED}" stroke-width="22"/>'
        + pill(960, 950, "NO WEIGHING NEEDED", RED, 54))
page("d056", "A PROMISE FROM THE KING", body)
# 58 some of the first coins in history
body = (f'<rect x="560" y="700" width="800" height="70" rx="12" fill="#6b3b22" stroke="{INK}" stroke-width="5"/><path d="M660 770 L620 950 M1260 770 L1300 950" stroke="{INK}" stroke-width="18"/>'
        f'<path d="M760 0 L1160 0 L1360 700 L560 700 Z" fill="#fff4cc" opacity="0.35"/>'
        + lump(760, 620, 70, "#e3cf8a", True) + lump(960, 610, 80, "#e3cf8a", True) + lump(1160, 620, 70, "url(#silver)", True))
page("d058", "SOME OF THE FIRST COINS", body)
# 59 Croesus: pure gold and pure silver coins
body = crown(960, 330, 1.3) + "".join(coin(560 + (k % 4) * 70, 640 - (k // 4) * 60, 60) for k in range(8))
body += "".join(coin(1150 + (k % 4) * 70, 640 - (k // 4) * 60, 60, "url(#silver)") for k in range(8))
body += pill(660, 830, "PURE GOLD", GOLD, 46, INK) + pill(1260, 830, "PURE SILVER", BLUE, 46)
page("d059", "KING CROESUS", body)
# 62 rulers put themselves on coins: free advertising
body = (coin(960, 540, 260, "url(#silver)", False) + crown(960, 500, 1.6)
        + "".join(f'<circle cx="{960 + 210*math.cos(k*math.pi/10):.0f}" cy="{540 + 210*math.sin(k*math.pi/10):.0f}" r="8" fill="{INK}" opacity="0.4"/>' for k in range(20))
        + pill(960, 930, "FREE ADVERTISING, IN EVERY POCKET", RED, 50))
page("d062", "THE RULER ON THE COIN", body)
# 64 put less silver in each coin
body = (coin(480, 540, 170, "url(#silver)") + f'<text x="480" y="790" font-size="46" fill="{INK}" text-anchor="middle">BEFORE</text>'
        + arrow(720, 540, 1180, 540, w=14) + f'<text x="950" y="480" font-size="44" fill="{RED}" text-anchor="middle">LESS SILVER</text>'
        + coin(1440, 540, 170, "#8d887f") + f'<text x="1440" y="790" font-size="46" fill="{INK}" text-anchor="middle">AFTER</text>'
        + pill(960, 940, "SAME COIN... CHEAPER METAL", RED, 50))
page("d064", "THE EMPEROR'S TRICK", body)
# 66 prices soared, trust crumbled
body = (f'<line x1="260" y1="860" x2="900" y2="860" stroke="{INK}" stroke-width="6"/><line x1="260" y1="860" x2="260" y2="320" stroke="{INK}" stroke-width="6"/>'
        f'<path d="M280 840 Q600 820 720 640 Q800 500 860 330" fill="none" stroke="{RED}" stroke-width="14" stroke-linecap="round" marker-end="url(#ah)"/>'
        f'<text x="290" y="370" font-size="46" fill="{INK}">PRICES</text>'
        f'<g filter="url(#sh)"><rect x="1100" y="420" width="560" height="220" rx="24" fill="#fff8ea" stroke="{INK}" stroke-width="6"/>'
        f'<text x="1380" y="575" font-size="120" fill="{INK}" text-anchor="middle">TRUST</text>'
        f'<path d="M1330 410 L1300 500 L1360 540 L1320 650" fill="none" stroke="{RED}" stroke-width="12" stroke-linejoin="round"/></g>'
        + pill(1380, 760, "CRUMBLING", RED, 50))
page("d066", "ROME'S MONEY PROBLEM", body)
# 68 coins are heavy
body = sack(960, 560, 1.6, "$") + f'<g transform="rotate(-10 960 330)"><text x="960" y="300" font-size="110" fill="{RED}" text-anchor="middle" stroke="{INK}" stroke-width="5">HEAVY!</text></g>'
page("d068", "THE TROUBLE WITH COINS", body)
# 69 Sichuan: a cart full of iron coins
body = (f'<g filter="url(#sh)"><rect x="560" y="460" width="760" height="230" rx="14" fill="#a8743c" stroke="{INK}" stroke-width="6"/>'
        f'<circle cx="720" cy="720" r="90" fill="#8a5a3a" stroke="{INK}" stroke-width="6"/><circle cx="1160" cy="720" r="90" fill="#8a5a3a" stroke="{INK}" stroke-width="6"/>'
        f'<line x1="1320" y1="520" x2="1560" y2="460" stroke="#8a5a3a" stroke-width="18" stroke-linecap="round"/></g>'
        + "".join(coinstring(600 + k * 52, 300 + (k % 3) * 20, 7) for k in range(14))
        + pill(960, 940, "IRON COINS: WORTH VERY LITTLE", RED, 48))
page("d069", "SICHUAN, CHINA", body)
# 70 leave your coins with a shop, carry a paper receipt
body = (f'<g filter="url(#sh)"><rect x="260" y="470" width="420" height="260" rx="16" fill="#8a5a3a" stroke="{INK}" stroke-width="6"/><rect x="260" y="430" width="420" height="80" rx="16" fill="#a8743c" stroke="{INK}" stroke-width="6"/>'
        f'<rect x="440" y="500" width="60" height="60" rx="8" fill="url(#gold)" stroke="{INK}" stroke-width="4"/></g>' + f'<text x="470" y="800" font-size="46" fill="{INK}" text-anchor="middle">COINS STAY AT THE SHOP</text>'
        + arrow(760, 580, 1120, 580, w=14)
        + f'<g filter="url(#sh)" transform="rotate(4 1440 580)"><rect x="1290" y="400" width="300" height="380" rx="10" fill="#fdf3dc" stroke="{INK}" stroke-width="5"/>'
        + "".join(f'<line x1="1330" y1="{460 + k*50}" x2="{1550 - (k%2)*60}" y2="{460 + k*50}" stroke="#b5a48a" stroke-width="8" stroke-linecap="round"/>' for k in range(5))
        + f'<rect x="1470" y="690" width="80" height="60" rx="6" fill="none" stroke="{RED}" stroke-width="6"/></g>' + f'<text x="1440" y="850" font-size="46" fill="{INK}" text-anchor="middle">YOU CARRY PAPER</text>')
page("d070", "A CLEVER TRICK", body)
# 71 1024: the jiaozi, the first official paper money (decorative note, no real inscription)
body = (f'<g filter="url(#sh)" transform="rotate(-2 960 560)"><rect x="700" y="230" width="520" height="660" rx="12" fill="#efe2c4" stroke="{INK}" stroke-width="6"/>'
        f'<rect x="735" y="265" width="450" height="590" rx="6" fill="none" stroke="#3a6ea5" stroke-width="6"/>'
        + "".join(f'<path d="M{755 + k*38} 320 q19 -20 38 0" fill="none" stroke="#3a6ea5" stroke-width="5"/>' for k in range(11))
        + "".join(f'<line x1="{770 + k*22}" y1="400" x2="{770 + k*22}" y2="760" stroke="#3a6ea5" stroke-opacity="0.45" stroke-width="5"/>' for k in range(13))
        + f'<rect x="1090" y="380" width="70" height="70" fill="{RED}" opacity="0.85"/><rect x="1090" y="480" width="70" height="140" fill="none" stroke="{RED}" stroke-width="8"/>'
        + f'<rect x="1090" y="650" width="70" height="70" fill="{RED}" opacity="0.85"/></g>'
        + pill(960, 960, "THE JIAOZI", RED, 56) + pill(1480, 420, "1024 AD", BLUE, 46))
page("d071", "THE FIRST PAPER MONEY", body)
# 72 Marco Polo: paper worth as much as gold
body = (note(330, 440, 440, 220, -4, "") + f'<text x="1000" y="560" font-size="140" fill="{INK}" text-anchor="middle">=</text>' + bar(1230, 470, 1.6)
        + f'<g filter="url(#sh)"><path d="M560 250 Q560 170 700 170 L1260 170 Q1400 170 1400 250 Q1400 330 1260 330 L820 330 L740 390 L760 330 L700 330 Q560 330 560 250 Z" fill="#fff" stroke="{INK}" stroke-width="5"/>'
        f'<text x="980" y="275" font-size="64" fill="{INK}" text-anchor="middle">PAPER... AS GOLD?!</text></g>'
        + pill(960, 900, "WHAT MARCO POLO COULDN'T BELIEVE", BLUE, 48))
page("d072", "A TRAVELLER'S SHOCK", body)
# 73 printing money is even more tempting
body = (f'<g filter="url(#sh)"><rect x="540" y="300" width="460" height="520" rx="18" fill="#6b3b22" stroke="{INK}" stroke-width="6"/>'
        f'<rect x="590" y="360" width="360" height="90" rx="10" fill="#8a5a3a" stroke="{INK}" stroke-width="5"/><circle cx="770" cy="560" r="80" fill="#a8743c" stroke="{INK}" stroke-width="6"/>'
        f'<line x1="1000" y1="420" x2="1120" y2="300" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><circle cx="1130" cy="290" r="26" fill="{RED}" stroke="{INK}" stroke-width="5"/></g>'
        + "".join(note(1080 + k * 40, 560 + k * 50, 300, 150, -10 + k * 8, "") for k in range(4)) + pill(960, 960, "EVEN MORE TEMPTING", RED, 52))
page("d073", "PRINTING MONEY", body)
# 76 Sweden tried something interesting
body = (f'<path d="M760 960 Q700 760 820 600 Q900 420 980 260 Q1060 200 1100 300 Q1060 480 1120 620 Q1200 800 1080 960 Z" fill="#e6cf9f" stroke="{INK}" stroke-width="6"/>'
        + pill(950, 640, "SWEDEN", RED, 52) + "".join(f'<path d="M{x} {y} l18 -36 l18 36 Z" fill="#7bb662" stroke="{INK}" stroke-width="3"/>' for x, y in ((860, 520), (940, 420), (1000, 760), (880, 820)))
        + f'<text x="1500" y="560" font-size="260" fill="{RED}" text-anchor="middle">?</text>')
page("d076", "MEANWHILE, IN EUROPE...", body)
# 77 giant copper money
body = (f'<g filter="url(#sh)"><rect x="560" y="330" width="560" height="560" rx="14" fill="url(#copper)" stroke="{INK}" stroke-width="7"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="34" fill="none" stroke="#7a3a1c" stroke-width="6"/>' for x, y in ((630, 400), (1050, 400), (630, 820), (1050, 820), (840, 610))) + '</g>'
        + coin(1400, 800, 44, "url(#copper)") + f'<text x="1400" y="900" font-size="40" fill="{INK}" text-anchor="middle">A NORMAL COIN</text>'
        + pill(1420, 430, "COPPER PLATE MONEY", RED, 46))
page("d077", "GIANT COPPER MONEY", body)
# 79 1661: Europe's first banknotes
body = note(560, 380, 800, 380, -3, "") + f'<text x="960" y="610" font-size="150" fill="{GREEN}" text-anchor="middle" opacity="0.85">1661</text>'
body += pill(960, 900, "EUROPE'S FIRST BANKNOTES", RED, 54)
page("d079", "PAPER WINS", body)
# 88 packets of mackerel as money
body = fishpack(700, 560, 1.3) + fishpack(1240, 600, 1.3) + fishpack(970, 380, 1.1) + pill(960, 900, "MACKEREL MONEY", BLUE, 56)
page("d088", "PRISON CURRENCY", body)
# 91 1950: eat now, pay later (generic card, no brand marks)
body = card_(560, 340, 800, 480, BLUE, -5) + f'<text x="960" y="210" font-size="0">.</text>' + pill(960, 930, "EAT NOW, PAY LATER", RED, 56)
body += pill(960, 270, "1950", RED, 64)
page("d091", "THE FIRST MODERN CREDIT CARD", body)
# 92 cash machines, online banking, tapping your phone
atm = (f'<g filter="url(#sh)"><rect x="240" y="320" width="380" height="560" rx="20" fill="#9aa3ad" stroke="{INK}" stroke-width="6"/><rect x="290" y="380" width="280" height="190" rx="10" fill="#e8fff7" stroke="{INK}" stroke-width="5"/>'
       + "".join(f'<rect x="{310 + (k%3)*80}" y="{610 + (k//3)*60}" width="60" height="44" rx="6" fill="#f3e3c3" stroke="{INK}" stroke-width="3"/>' for k in range(9)) + '</g>')
laptop = (f'<g filter="url(#sh)"><rect x="780" y="420" width="380" height="250" rx="14" fill="{INK}"/><rect x="800" y="440" width="340" height="210" rx="6" fill="#e8fff7"/>'
          f'<path d="M740 680 L1200 680 L1170 730 L770 730 Z" fill="#9aa3ad" stroke="{INK}" stroke-width="5"/><rect x="830" y="480" width="180" height="20" rx="8" fill="{TEAL}"/><rect x="830" y="520" width="260" height="20" rx="8" fill="#b9d8cf"/></g>')
body = atm + laptop + phone(1520, 560, 1.0, tick(0, 0, 50)) + "".join(f'<path d="M{1640 + k*26} {480 - k*10} q30 80 0 160" fill="none" stroke="{TEAL}" stroke-width="8" stroke-linecap="round"/>' for k in range(3))
for x, t in ((430, "CASH MACHINES"), (970, "ONLINE BANKING"), (1520, "TAP TO PAY")):
    body += f'<text x="{x}" y="950" font-size="46" fill="{INK}" text-anchor="middle">{t}</text>'
page("d092", "THEN CAME...", body)
# 99 2009: Bitcoin, no bank in charge
bank = (f'<g filter="url(#sh)"><path d="M1180 420 L1430 300 L1680 420 Z" fill="#c9cdd2" stroke="{INK}" stroke-width="5"/>'
        + "".join(f'<rect x="{1210 + k*90}" y="440" width="50" height="260" fill="#e1e4e8" stroke="{INK}" stroke-width="4"/>' for k in range(5))
        + f'<rect x="1170" y="700" width="520" height="40" fill="#c9cdd2" stroke="{INK}" stroke-width="5"/></g>')
body = btc(600, 540, 230) + bank + cross(1430, 520, 200) + pill(960, 930, "DIGITAL MONEY, NO BANK IN CHARGE", RED, 48)
page("d099", "2009: BITCOIN", body)
# 105 Tap. Beep. Paid.
reader = (f'<g filter="url(#sh)"><rect x="1020" y="420" width="380" height="460" rx="40" fill="#3b3f45" stroke="{INK}" stroke-width="6"/><rect x="1060" y="460" width="300" height="190" rx="14" fill="#e8fff7"/></g>'
          + tick(1210, 555, 70))
body = reader + f'<g transform="rotate(-18 760 560)">{phone(760, 560, 1.05, "")}</g>' + "".join(f'<path d="M{900 + k*30} {470 - k*10} q34 90 0 180" fill="none" stroke="{TEAL}" stroke-width="9" stroke-linecap="round"/>' for k in range(3))
body += pill(960, 960, "PAID", GREEN, 60)
page("d105", "TAP. BEEP. PAID.", body)
# 106 no goat, no shells, no stone: just a number
body = (goat(330, 480, 0.85) + cross(370, 470, 120) + cowrie(760, 480, 0.9) + cross(760, 480, 110) + rai(1150, 480, 120) + cross(1150, 480, 120)
        + arrow(1320, 480, 1460, 480, w=12) + phone(1640, 480, 0.85, f'<text x="0" y="20" font-size="60" fill="{TEAL}" text-anchor="middle">8.99</text>')
        + pill(960, 880, "JUST A NUMBER MOVING BETWEEN COMPUTERS", BLUE, 46))
page("d106", "WHAT MONEY IS NOW", body)
print("set 2 cards written")
