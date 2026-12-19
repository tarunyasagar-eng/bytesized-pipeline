"""Script + movie-style shot plan for "How a Melted Candy Bar Gave Us the Microwave" (owner pick 2026-12-19, script approved).
The narration text is read from script_review.md (the approved version), one segment per paragraph, so it can't drift.
Cast (only who the script names; everyone who recurs has one fixed look and a reference sheet in cast/):
  Byte        the viewer's "you" (cold open, chapters 5-6, outro), cast/byte1_ref.png, code B
  percy       adult Percy Spencer in the lab, cast/percy_ref.png, code "C: percy | ..."
  kidpercy    Percy as a boy/teen (chapter 1), cast/kidpercy_ref.png
  sailor      Percy in the Navy (chapter 1), cast/sailor_ref.png
  colleague   the doubtful colleague in the egg scene, cast/colleague_ref.png
  One-off people (aunt and uncle, Randall and Boot, the historian, factory workers, the chef, two 1950s neighbours)
  appear in one shot only and are described differently from everyone else.
Recurring places: Percy's 1940s lab (LAB), Byte's kitchen (KITCHEN), the Radarange restaurant kitchen, the spool mill.
Codes: B/S/C/E as in moon_story, "D: id | description" = diagram card (make_cards.py), "R: file" = reuse a frame,
"...@@word" = cut to that picture on that spoken word."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
F = "with dot eyes and a small mouth"
BYTE = "Byte (the only stickman in an orange cap and teal hoodie)"
PERCY = (f"Percy, a stickman man {F}, a plain round white head, small round wire glasses, "
         "a white lab coat over a grey suit with a dark red tie, and brown shoes")
KID = f"young Percy, a small stickman boy {F}, a plain round white head, a brown flat cap, a patched beige shirt with brown braces and short grey trousers"
SAILOR = f"Percy as a young sailor, a stickman {F}, a plain round white head, a white sailor uniform with a navy blue collar and a white sailor cap"
COLL = f"the colleague, a stickman man {F}, a plain round white head, thick black glasses, a yellow bow tie and a brown vest over a light blue shirt"
LAB = ("a 1940s electronics lab with wooden workbenches, glowing vacuum tubes, copper parts, coiled cables, "
       "round dials and gauges with no writing, and tall factory windows")
RIG = "a big humming magnetron test machine with glowing orange vacuum tubes, copper pipes and round dials with no writing"
KITCHEN = ("a bright modern kitchen with white cabinets, a wooden counter with a white microwave oven, a fruit bowl, "
           "plants on the windowsill and a big window")
REST = "a 1940s restaurant kitchen with steel counters, pots and pans hanging, and checkered floor tiles"
RANGE = "a giant steel 1947 microwave oven as tall as a refrigerator, with a small door window and round dials, no writing on it"
MILL = "an old wooden spool mill with spinning leather belts, piles of wooden thread spools and dusty sunbeams"
FARM = "a small wooden farmhouse in snowy 1890s Maine with pine trees and a smoking chimney"
CANDY = "a candy bar in a plain red wrapper with no writing"
NP = "no people"

SHOTS = {
# ---------------- cold open ----------------
0: [f"B: {BYTE} standing next to {RIG} in {LAB}, touching his hoodie pocket, surprised face",
    f"S: close-up of {RIG}, glowing tubes humming, {NP}@@warm"],
1: [f"S: {CANDY} melted into brown goo and dripping off the edge of a wooden workbench, {NP}",
    f"B: {BYTE} holding up a dripping melted candy bar between two fingers, grossed-out face, in {LAB}@@goo"],
2: [f"S: {LAB}, calm and tidy, no fire and no stove anywhere, {NP}",
    f"B: {BYTE} looking around {LAB} with a confused face, palms up@@room"],
3: [f"B: {BYTE} shrugging and wiping his hand with a white paper napkin in {LAB}, bored face"],
4: [f"C: percy | {PERCY} standing in {LAB}, looking down at his coat pocket with one finger raised, curious face",
    f"S: a cosy kitchen at night with a glowing microwave oven on the counter, {NP}@@kitchen"],
5: ["D: d_question | a melted candy bar, a big question mark, and a microwave oven",
    f"B: {BYTE} in {KITCHEN} looking at the microwave oven with a puzzled face, finger on chin@@what"],
6: [f"S: a raw egg bursting out of an old metal kettle in a splash of yellow yolk on a lab bench, {NP}@@egg",
    "D: d_heavy | the giant first microwave oven on a balance scale against four stickman figures@@oven",
    f"S: a flat bar of chocolate on a white plate with a neat row of evenly spaced melted spots, {NP}@@speed"],
7: [f"B: {BYTE} pressing the start button of the white microwave oven in {KITCHEN}, the oven light glowing, big grin"],
# ---------------- chapter 1 ----------------
8: [f"C: percy | {PERCY} standing in {LAB} with his arms crossed, smiling at the viewer",
    f"C: percy | close-up portrait of {PERCY} in {LAB}, friendly smile@@Percy"],
9: [f"S: {FARM}, {NP}",
    f"S: a stickman aunt {F} with a hair bun, a long dark green dress and a white apron, and a stickman uncle {F} in blue overalls "
    f"and a straw hat, holding a tiny baby wrapped in a blanket on the porch of {FARM}@@aunt"],
10: [f"C: kidpercy | {KID} sitting alone on the porch steps of a small wooden farmhouse with an empty rocking chair beside him, "
     "autumn leaves falling, sad face"],
11: [f"C: kidpercy | {KID} carrying a tall stack of wooden spools in {MILL}, tired face",
     f"S: an old wooden mill building beside a river at sunrise, smoke from its chimney, {NP}@@sunrise"],
12: [f"S: an empty old schoolroom with wooden desks, an iron stove and a blank chalkboard, {NP}",
     f"C: kidpercy | {KID} looking in through the window of a small schoolhouse from outside, wistful face@@diploma"],
13: [f"C: kidpercy | {KID} staring amazed at a glowing light bulb hanging from a wire in {MILL}, eyes wide"],
14: [f"S: a big old paper mill beside a river with brand-new wooden electric poles and wires, 1910, {NP}",
     f"C: kidpercy | {KID} on a wooden ladder wiring a big electric switchboard covered in glowing bulbs and switches "
     "in a paper mill, determined face@@taught"],
15: [f"S: a huge ocean liner with four funnels sinking at night in an icy sea, icebergs and tiny lifeboats, {NP}",
     f"S: a ship's radio room at night with an old telegraph key, sparking radio equipment and headphones on the desk, {NP}@@radio"],
16: [f"C: kidpercy | {KID} wearing big old headphones next to a homemade crystal radio set on a wooden table, excited face"],
17: [f"C: sailor | {SAILOR} tapping a telegraph key with headphones on in a navy ship's radio room",
     f"C: sailor | {SAILOR} reading a thick textbook by lantern light on a ship's deck at night under the stars@@night"],
18: [f"S: a small 1920s brick workshop building near Boston with trees and a gravel path, no signs, {NP}",
     f"C: percy | {PERCY} soldering wires at a workbench in {LAB}, focused@@Raytheon"],
19: [f"S: a mysterious copper device glowing on a dark velvet cloth in a dark room, dramatic light, {NP}",
     f"S: a squadron of old propeller planes with no markings flying above the clouds at sunset, {NP}@@war"],
20: [f"C: percy | {PERCY} in a dim {LAB} leaning toward the viewer with a raised finger and a mysterious smile"],
# ---------------- chapter 2 ----------------
21: [f"S: an old city at night in 1940 with searchlight beams crossing the sky above dark rooftops and chimneys, {NP}",
     f"S: dark silhouettes of old propeller bombers with no markings flying through the night sky over clouds, {NP}@@bombers"],
22: [f"S: a 1940s radar station on a seaside cliff with a big lattice radar antenna and a small hut, at dusk, {NP}",
     "D: d_radar | a radar dish sending waves to a plane and catching the echo@@bounce"],
23: ["D: d_shortwaves | long waves give a blurry blob, short waves give a sharp plane",
     f"S: a submarine periscope poking out of a dark calm sea at night, a small white wake, {NP}@@periscope"],
24: [f"S: a messy 1940 lab bench with broken glass tubes, tangled wires and a puff of smoke, {NP}"],
25: [f"S: a red brick university building with tall arched windows in 1940, {NP}",
     f"S: two stickman scientists {F} in a 1940 university lab, one in a brown tweed jacket with a green bow tie, the other in a "
     "navy sweater vest with rolled-up sleeves, proudly holding up a small copper block@@Randall",
     f"S: close-up of a small round copper block with eight holes drilled in a ring around a centre hole on a wooden bench, {NP}@@hold"],
26: [f"S: the round copper block glowing hot orange with beams of energy shooting out of it in a dark lab, {NP}"],
27: [f"S: an old brick factory with a broken roof and smoke rising at dawn, rubble in the yard, {NP}"],
28: [f"S: an old grey steamship crossing the stormy Atlantic Ocean at night, big waves, {NP}",
     f"S: a small black metal box with brass corners locked on a table in a ship's cabin, a porthole showing the stormy sea, {NP}@@carried"],
29: [f"S: a stickman historian {F} with white hair, round spectacles and a tweed jacket writing in a big book at a desk "
     "piled with old books, lamp light, the pages show only wavy lines",
     f"S: the small black metal box open on a table with the glowing copper block inside, golden light, {NP}@@valuable"],
30: [f"S: a 1941 factory floor where three stickman workers {F}, one in a flat cap, one with a red headscarf and one in grey overalls, "
     "carefully carve copper blocks by hand at lathes",
     "D: d_17 | seventeen small copper blocks: about 17 a day@@seventeen"],
31: [f"C: percy | {PERCY} standing with his arms crossed on a 1941 factory floor, unimpressed face, shaking his head"],
32: [f"C: percy | {PERCY} holding up a metal sheet with neat shapes punched out of it like a cookie cutter sheet, excited face",
     f"S: a big 1940s punch press stamping copper shapes out of a metal sheet, sparks, {NP}@@punch"],
33: ["D: d_production | a short bar for 17 a day and a giant bar for 2,600 a day",
     f"S: a long conveyor belt carrying hundreds of shiny copper blocks in neat rows through a big factory, {NP}@@shot"],
34: [f"C: percy | {PERCY} standing proudly with his hands on his hips in front of rows of big radar machines, confident smile"],
35: [f"C: percy | {PERCY} standing right next to {RIG} in {LAB}",
     f"S: close-up of {CANDY} peeking out of the pocket of a white lab coat@@candy"],
# ---------------- chapter 3 ----------------
36: [f"C: percy | {PERCY} turning a dial on {RIG} in {LAB}, focused face, the tubes glowing"],
37: [f"C: percy | {PERCY} frozen next to {RIG}, looking down at his coat pocket, surprised face"],
38: [f"S: {CANDY} melted and oozing brown goo on a lab bench, {NP}",
     f"C: percy | {PERCY} holding up a dripping melted candy bar in {LAB}, amazed face@@melted"],
39: [f"C: percy | {PERCY} rolling up his sleeves next to {RIG}, eager grin"],
40: [f"C: percy | {PERCY} holding a small paper bag of popcorn kernels up to {RIG} in {LAB}"],
41: [f"S: popcorn kernels bursting into fluffy white popcorn in mid-air next to glowing vacuum tubes, {NP}"],
42: [f"C: percy | {PERCY} laughing as fluffy popcorn flies all around him in {LAB}",
     f"S: popcorn scattered all over the workbenches and the floor of {LAB}, {NP}@@first"],
43: [f"S: a raw egg sitting inside an old metal kettle on a lab bench with a metal horn aimed at it, {NP}",
     f"C: percy | {PERCY} aiming a metal horn connected to {RIG} at an old kettle on the bench@@aimed"],
44: [f"C: colleague | {COLL} leaning in close and peering into an old metal kettle on a lab bench, doubtful face, in {LAB}"],
45: [f"S: a raw egg exploding out of an old metal kettle in a big splash of yellow yolk, {NP}",
     f"C: colleague | {COLL} with his face and glasses splattered with yellow egg yolk, shocked face, in {LAB}@@face"],
46: ["R: n043_0_a.png", "D: d_egg | an egg cut in half: steam builds up inside with nowhere to go, then BANG@@inside", "R: n045_0_a.png@@Bang"],
47: [f"C: percy | {PERCY} jumping with joy with both fists in the air in {LAB}"],
48: ["D: d_patent | a patent paper with a drawing of an oven box: filed 8 October 1945",
     f"S: a fountain pen and a red wax seal on a wooden office desk, warm lamp light, {NP}@@filed"],
49: ["D: d_bonus | a big $2 plaque next to a microwave oven",
     f"C: percy | {PERCY} holding two small silver coins in his open palm, awkward smile, in {LAB}@@Reportedly"],
50: [f"C: percy | close-up of {PERCY} with a flat, unimpressed face, holding two small silver coins"],
51: [f"S: {RANGE} standing in an empty warehouse, much taller than the door beside it, {NP}"],
# ---------------- chapter 4 ----------------
52: [f"S: a wooden box overflowing with folded blank paper slips on an office desk, {NP}",
     "D: d_name | RADAR + RANGE = RADARANGE@@winner"],
53: [f"S: {RANGE} in {REST}, {NP}"],
54: ["D: d_heavy | the giant oven: about 6 feet tall, about 750 pounds, as heavy as four grown men",
     f"S: a stickman chef {F} in a tall white chef hat and apron standing next to {RANGE} in {REST}, the oven much taller than him@@feet"],
55: [f"S: the back of {RANGE} with copper water pipes, a tap and a rubber hose connected, a puff of steam, {NP}"],
56: ["D: d_price | the oven's price tag: thousands of dollars, more than a new car",
     f"S: a shiny 1940s car parked on a quiet street, {NP}@@car"],
57: [f"S: {RANGE} in a busy {REST}, plates of hot food on the counter, {NP}",
     f"S: the steel kitchen of an old train dining car with a big steel oven, the countryside outside the window, {NP}@@Trains",
     f"S: a huge ocean liner sailing on a sunny sea, {NP}@@liners",
     f"S: a sleek white cargo ship with a rounded bow sailing on a calm sea, {NP}@@Savannah"],
58: [f"S: a 1955 kitchen with pastel mint cabinets and a big built-in wall microwave oven with chrome trim, {NP}",
     f"S: a dusty 1955 appliance shop with a big microwave oven on display under cobwebs, no signs, {NP}@@nobody"],
59: [f"S: a stickman woman {F} with curly red hair and a polka-dot dress peeking nervously at a big microwave oven from behind a "
     "kitchen door in 1955",
     f"S: a stickman man {F} with a black moustache and a brown cardigan holding his dinner plate away from a big microwave oven, "
     "worried face, 1955 kitchen@@dinner"],
60: [f"S: a small 1967 countertop microwave oven with wood-grain sides and a big round dial on the counter of an orange and brown "
     f"1960s kitchen, {NP}",
     "D: d_495 | price tag: $495, 1967@@four"],
61: [f"S: a cosy 1960s family kitchen with the small wood-grain countertop microwave and a set dinner table, {NP}"],
62: ["D: d_adoption | homes with a microwave: about 1 in 4 in 1986, about 9 in 10 in 1997",
     f"S: a 1990s suburban street of houses at dusk with warm lit windows, {NP}@@nineteen ninety"],
63: ["D: d_shrink | the giant 1947 oven next to a small modern microwave",
     f"S: a small modern white microwave oven on a kitchen counter, {NP}@@box"],
64: [f"B: {BYTE} peering curiously into the glowing window of the microwave oven in {KITCHEN}"],
# ---------------- chapter 5 ----------------
65: [f"B: {BYTE} pressing the start button of the microwave in {KITCHEN}, listening with a hand at his ear",
     f"S: cutaway view inside a modern microwave oven showing a small glowing magnetron box behind the side wall, {NP}@@magnetron"],
66: ["R: n065_1_a.png", "D: d_box | microwaves bouncing back and forth inside the metal box@@bounce"],
67: [f"S: a bowl of steaming tomato soup on the glass turntable inside a microwave oven, close-up, {NP}",
     f"S: extreme close-up of the surface of the soup with tiny glowing droplets, like a microscope view, {NP}@@water"],
68: ["R: n067_1_a~close.png", "D: d_molecule | a water molecule like a tiny magnet with a plus end and a minus end@@tiny"],
69: ["R: n065_1_a~close.png", "D: d_flip | the electric field flipping back and forth: about 2.45 billion times a second@@flip"],
70: ["D: d_twist | rows of water molecules twisting back and forth to follow the field", "R: n067_1_a.png@@Back", "R: d_twist.png@@Billions"],
71: ["D: d_heat | jiggling molecules bumping into their neighbours and glowing warm", "R: n067_0_a~close.png@@heat"],
72: [f"S: a cold empty dinner plate beside a bowl of steaming food inside a microwave oven, {NP}",
     f"B: {BYTE} holding a steaming bowl of soup in {KITCHEN}, happy face@@dance"],
73: [f"B: {BYTE} touching the cool rim of a plate with one finger while the soup on it steams, surprised face, in {KITCHEN}"],
74: [f"S: close-up of a microwave oven door with a metal mesh of tiny holes and a glowing plate of food behind it, {NP}",
     "D: d_mesh | a big 12 cm microwave can't fit through the tiny holes, but small light waves pass through@@microwave"],
75: [f"B: {BYTE} watching a plate of food spin through the window of the microwave door in {KITCHEN}, happy face"],
76: ["D: d_hotspots | a pattern of hot and cold patches a few centimetres apart",
     f"S: a glass turntable spinning a plate of food inside a microwave oven, {NP}@@turntable"],
77: [f"S: a frozen block of frosty food on a plate inside a microwave oven, ice crystals, {NP}",
     "D: d_ice | water molecules locked in an ice crystal can't twist@@crystal"],
78: [f"S: a metal fork on a plate inside a microwave oven with bright blue sparks at its tips, {NP}"],
79: [f"B: {BYTE} wearing safety goggles over his cap, standing proudly next to the microwave in {KITCHEN}"],
# ---------------- chapter 6 ----------------
80: [f"B: {BYTE} holding up a big flat chocolate bar with a grin in {KITCHEN}"],
81: [f"B: {BYTE} lifting the round glass turntable out of the open microwave in {KITCHEN}",
     f"S: a flat chocolate bar on a white plate inside a microwave oven with no turntable, {NP}@@flat"],
82: [f"S: a flat chocolate bar with a neat row of evenly spaced melted spots and a plain wooden ruler with only tick marks beside it, {NP}",
     "D: d_choc | melted spots about 6 cm apart: half of one microwave@@half"],
83: ["R: d_choc.png", "D: d_math | 12 cm x 2.45 billion waves every second@@multiply"],
84: ["D: d_light | = about 300,000 km per second, the speed of light",
     f"B: {BYTE} with his jaw dropped and eyes wide in {KITCHEN}, amazed@@speed"],
85: [f"B: {BYTE} happily biting a chocolate bar in {KITCHEN}",
     f"C: percy | {PERCY} smiling and giving a thumbs-up in {LAB}@@Percy"],
86: [f"S: two halves of a green grape side by side on a small plate inside a microwave oven, {NP}"],
87: [f"S: a glowing purple-white plasma fireball crackling between two grape halves inside a dark microwave oven, {NP}"],
88: ["D: d_grape | two grape halves trap the microwaves until the energy bursts out as plasma (2019 study)", "R: n086_0_a~close.png@@grape", "R: n087_0_a.png@@bursts"],
89: [f"B: {BYTE} shaking his head and wagging one finger next to the microwave in {KITCHEN}, serious face"],
90: ["D: d_wifi | microwave oven 2.45 GHz and Wi-Fi 2.4 GHz: almost the same wave",
     f"B: {BYTE} frowning at a laptop on the kitchen table while the microwave runs behind him in {KITCHEN}@@slows"],
# ---------------- outro ----------------
91: [f"B: {BYTE} with one finger on the start button of the microwave in {KITCHEN}, looking at the viewer"],
92: ["R: n011_0_a.png", "R: n028_1_a.png@@secret", "R: n038_0_a.png@@candy", "R: n042_0_a.png@@popcorn", "R: n045_1_a.png@@unlucky"],
93: [f"C: percy | {PERCY} standing proudly beside a long shelf full of small brass inventions and gadgets in {LAB}",
     "D: d_hall | well over 100 patents and the National Inventors Hall of Fame@@place"],
94: ["R: n038_0_a.png", f"C: percy | {PERCY} with a finger on his chin looking thoughtfully at the viewer in {LAB}@@why"],
95: [f"B: {BYTE} looking curiously around {KITCHEN} at a toaster and a kettle, finger on chin"],
96: [f"B: {BYTE} waving goodbye at the viewer in {KITCHEN}, big smile"],
}
PAUSE = {7: 0.6, 20: 0.6, 35: 0.6, 51: 0.6, 64: 0.6, 79: 0.6, 90: 0.6, 96: 0.6,
         5: 0.45, 16: 0.45, 31: 0.45, 38: 0.45, 41: 0.45, 45: 0.45, 50: 0.5, 59: 0.45, 84: 0.45, 87: 0.45, 89: 0.45, 94: 0.5}

text = open(os.path.join(D, "script_review.md")).read().split("## Sources")[0]
segs = []
for block in text.split("\n## ")[1:]:
    head, *rest = block.split("\n")
    first = True
    for line in rest:
        if line.strip():
            i = len(segs)
            segs.append({"text": line.strip(), "pause": PAUSE.get(i, 0.35), "shots": SHOTS[i], **({"ch": head.strip()} if first else {})})
            first = False
assert len(segs) == len(SHOTS), (len(segs), len(SHOTS))
meta = dict(
    hook_line="Imagine you're standing next to a humming machine... and you feel something warm and sticky in your pocket.",
    summary=("How a self-taught orphan, a top-secret wartime radar part and one melted candy bar gave the world the microwave oven: "
             "the popcorn test, the exploding egg, the reported $2 patent bonus, the 750-pound first oven, what really happens to the "
             "water in your food, and how to measure the speed of light with a chocolate bar."),
    bullets=["Percy Spencer: the orphan who taught himself electricity", "The cavity magnetron: the most valuable cargo of the war",
             "The melted candy bar, the popcorn and the exploding egg", "The Radarange: an oven as tall as a man",
             "What a microwave really does to the water in your food", "Kitchen science: the speed of light with chocolate, grape plasma, Wi-Fi"],
    sources=[l[2:] for l in open(os.path.join(D, "script_review.md")).read().split("## Sources")[1].splitlines() if l.startswith("- ")],
    cta="Subscribe to ByteSized AI for more stories behind the everyday things around you. What should we explain next?",
    hashtags=["#microwave", "#inventions", "#history", "#science", "#ByteSizedAI"],
    tags=["microwave oven", "how the microwave was invented", "percy spencer", "invention history", "magnetron", "radarange",
          "science explained", "kitchen science", "speed of light chocolate", "history of inventions"],
    categoryId=27)
script = dict(title="How a Melted Candy Bar Gave Us the Microwave", voice="chatterbox:michael_onyx40",
              notes="Owner picked 2026-12-19, script approved 2026-12-19. Same voice and pipeline as Moon v3.", segments=segs, meta=meta)
json.dump(script, open(os.path.join(D, "script.json"), "w"), indent=1)
words = sum(len(s["text"].split()) for s in segs)
new = sum(1 for s in segs for c in s["shots"] if c[0] in "SBCE")
cards = sorted({c.split("|")[0][2:].strip() for s in segs for c in s["shots"] if c.startswith("D:")})
print(len(segs), "segments,", words, "words |", new, "new images |", len(cards), "cards:", " ".join(cards))
