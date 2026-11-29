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
def page(cid, title, body, sub=""):
    t = (f'<text x="110" y="150" font-size="88" fill="{INK}">{title}</text>'
         f'<rect x="110" y="172" width="{min(1700, 46 * len(title))}" height="12" rx="6" fill="{RED}"/>')
    if sub: t += f'<text x="110" y="240" font-size="46" fill="#7a5a3a">{sub}</text>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">{DEFS}'
           f'<rect width="1920" height="1080" fill="#f3e3c3"/><rect width="1920" height="1080" fill="url(#dots)"/>{t}{body}'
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
