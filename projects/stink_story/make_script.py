"""Script + movie-style shot plan for "The Stink That Saved London" (owner pick 2026-12-28, script approved 2026-12-28).
The narration text is read from script_review.md (the approved version), one segment per paragraph, so it can't drift.
Cast (only who the script names; everyone who recurs has one fixed look and a reference sheet in cast/):
  Byte        the viewer's "you" (cold open on the bridge, chapter 5 science, chapter 6, outro), cast/byte1_ref.png, code B
  bazalgette  Joseph Bazalgette, chapter 4 onwards, cast/bazalgette_ref.png, code "C: bazalgette | ..."
  faraday     Michael Faraday, chapter 1, cast/faraday_ref.png
  snow        John Snow, chapters 2 and 5, cast/snow_ref.png
  disraeli    Benjamin Disraeli, cold open and chapter 3, cast/disraeli_ref.png
  One-off people (night-soil men, MPs, brewery workers, the Prince of Wales) appear only where the line names them,
  each described differently from everyone else.
Recurring places: the 1858 bridge and river (BRIDGE, RIVER), Parliament's chamber (COMMONS), Snow's Broad Street (SOHO),
the sewer tunnels (TUNNEL), the pumping-station hall (PUMPHALL), Byte's modern riverside (MODERN).
Codes: B/S/C/E as in moon_story, "D: id | description" = diagram card (make_cards.py), "R: file" = reuse a frame,
"...@@word" = cut to that picture on that spoken word."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
F = "with dot eyes and a small mouth"
C = json.load(open(os.path.join(D, "cast_descriptors.json")))
BYTE = "Byte (the only stickman in an orange cap and teal hoodie)"
BAZ, FAR, SNOW, DIZ = C["bazalgette"], C["faraday"], C["snow"], C["disraeli"]
BRIDGE = ("an old stone bridge over the murky brown River Thames in 1858 London, sailing barges on the water, "
          "smoky chimneys and old brick warehouses along the banks, hazy summer sun")
RIVER = ("the murky brown River Thames in 1858 London, greenish-brown sludge on the muddy banks, old wooden barges "
         "and brick warehouses, hazy heat")
STREET = "a crowded 1850s London street with tall brick houses, cobblestones, horse carts and gas lamps"
COMMONS = ("a grand Victorian debating chamber with green leather benches, dark carved wood panelling and tall gothic "
           "windows looking out over the river")
PARL = "a huge gothic stone parliament building with tall towers standing right on the riverbank in 1858, the murky river in front"
SOHO = "a narrow 1854 London street with brick houses and an old black iron water pump with a long handle on the pavement"
TUNNEL = "a huge round brick sewer tunnel being built in 1860s London, wooden scaffolding, lanterns glowing on the curved brick walls"
PUMPHALL = ("the inside of a Victorian pumping station hall with huge iron columns painted green and red, ornate "
            "decorative ironwork, giant steam engine beams and brass railings")
MODERN = "a modern riverside path along the clean blue River Thames in London, modern glass buildings and trees, sunny day"
NP = "no people"

SHOTS = {
# ---------------- cold open ----------------
0: [f"B: {BYTE} standing on {BRIDGE}, fanning himself with one hand, sweaty hot face",
    f"S: {BRIDGE}, heat shimmering in the air, {NP}@@hot"],
1: [f"B: {BYTE} leaning over the stone railing of the bridge and looking down at the river, curious face",
    f"B: {BYTE} recoiling from the railing with both hands over his nose, eyes squeezed shut, on {BRIDGE}@@smell"],
2: [f"B: close-up of {BYTE} with watery eyes pulling the collar of his teal hoodie up over his nose, disgusted face",
    f"B: {BYTE} on the bridge with his hoodie pulled over his nose, green stink lines in the air around him, miserable face@@help"],
3: [f"S: close-up of the murky brown river water bubbling and thick with sludge, floating rubbish, {NP}",
    f"S: {RIVER}, {NP}@@mud"],
4: [f"S: {STREET}, many different stickman Londoners {F} in Victorian clothes, top hats, bonnets and flat caps, walking about"],
5: [f"S: {PARL}, {NP}",
    f"C: disraeli | {DIZ} holding a white handkerchief over his nose in {COMMONS}, disgusted face@@powerful",
    "D: d_18days | a calendar: 15 July to 2 August = 18 days@@eighteen"],
6: ["D: d_questions | a murky river, a nose with a question mark, and a hidden tunnel under a city",
    f"C: bazalgette | {BAZ} standing in {TUNNEL}, proudly pointing at the brick walls@@engineer"],
7: [f"C: faraday | {FAR} on a small wooden steamboat on {RIVER}, dropping small white cards into the water@@scientist",
    "S: tall velvet curtains hanging over a gothic window, dripping wet with a pale chemical, a bucket below, no people@@curtains",
    f"S: a huge neat stack of red bricks piled high on a Victorian building site, {NP}@@bricks"],
8: [f"B: {BYTE} pinching his nose shut and giving a thumbs-up on {BRIDGE}, determined grin"],
# ---------------- chapter 1 ----------------
9: [f"S: a bird's-eye view of a huge sprawling 1850s London with smoky chimneys, church spires and the winding river, {NP}",
    f"S: {STREET}, busy with stickman Londoners {F} in different Victorian clothes, carts and market stalls@@growing"],
10: [f"S: a cutaway view of a Victorian brick house showing a dark brick cesspit pit dug under the floor, {NP}",
     "D: d_cesspit | a house with a cesspit under it: everything collects in a hole@@cesspit"],
11: [f"S: two stickman night-soil men {F}, one in a brown flat cap and a leather apron, one in a red neckerchief and grey waistcoat, "
     "shovelling into a wooden cart by lantern light at night in a narrow 1850s alley",
     f"S: a wooden horse cart rolling along a country lane at dawn towards green fields and farms, {NP}@@farms"],
12: [f"S: a shiny new Victorian flushing toilet with a blue and white patterned porcelain bowl, a high wooden cistern and a pull chain, "
     f"in a tiled room, {NP}"],
13: ["D: d_flush | each flush adds lots of water: the cesspit overflows",
     f"S: a Victorian street with workmen's tools beside an open trench where brick drain pipes join a house to the street, {NP}@@connecting"],
14: ["D: d_sewers | pipes from houses run downhill into the river",
     f"S: a big brick sewer outlet pouring dark brown water into the River Thames, {NP}@@Thames"],
15: [f"S: three different stickman Londoners {F} on the muddy riverbank: a fisherman in a blue jacket, a washerwoman in a striped "
     "apron with a basket of laundry, and a dock worker in a flat cap carrying a crate",
     f"S: an old Victorian water company pumping house by the river with big iron pipes leading from the water, {NP}@@drinking"],
16: [f"C: faraday | {FAR} sitting on a small wooden steamboat on {RIVER}, looking at the water with a serious face",
     "R: n016_0_a~close.png@@test"],
17: [f"C: faraday | close-up of {FAR}'s hands tearing a white card into small pieces, a wooden boat rail behind",
     f"S: small pieces of white card dropping into murky brown river water, {NP}@@dropped"],
18: [f"S: close-up underwater view of murky brown water where a small white card fades out of sight just under the surface, {NP}",
     f"C: faraday | {FAR} leaning over the boat rail and staring at the water in shock@@inch"],
19: [f"C: faraday | {FAR} writing a letter with a quill pen at a wooden desk by candlelight, papers covered in wavy lines",
     "D: d_brown | a glass of opaque pale brown river water@@opaque",
     "D: d_cartoon | a simple cartoon: a scientist holding out a card to a grumpy old river man covered in mud@@cartoon"],
20: [f"S: a group of different stickman Londoners {F} in top hats and bonnets laughing and pointing at a newspaper",
     f"S: {RIVER}, still brown and dirty, a dead fish floating, {NP}@@nobody"],
21: [f"S: a creepy greenish fog drifting low over {RIVER} at dusk, {NP}"],
# ---------------- chapter 2 ----------------
22: [f"S: a dark Victorian London street at night with a thick greenish fog swirling between the houses, an eerie glow, {NP}",
     "D: d_cholera | the word CHOLERA in big dripping green letters@@cholera"],
23: [f"S: a quiet Victorian bedroom with an empty bed and a cup of tea going cold on the bedside table, morning light, {NP}",
     "D: d_deaths | a map of London with many small dark dots@@tens"],
24: [f"S: three different Victorian stickman doctors {F} in top hats and black coats, one with a white beard, one with spectacles, "
     "one with a red cravat, nodding together confidently in a wood-panelled room"],
25: [f"S: a spooky greenish poisonous fog rising from a pile of rotting rubbish in a Victorian alley, {NP}",
     "D: d_miasma | MIASMA = bad air (the old theory)@@miasma"],
26: ["D: d_fog | rotting filth gives off a fog, the fog makes you sick (what people believed)",
     f"S: a Victorian stickman gentleman {F} in a grey top hat holding a perfumed handkerchief to his nose as he hurries past "
     "a smelly alley, worried face@@deadly"],
27: [f"C: snow | {SNOW} standing in a Victorian doctor's study full of books, arms crossed, doubtful face",
     f"C: snow | close-up portrait of {SNOW}, thoughtful face@@Snow"],
28: [f"C: snow | {SNOW} writing at a desk piled with papers and a small booklet, candle light",
     f"S: the three Victorian doctors from before waving their hands dismissively and turning away in a wood-panelled room, "
     f"{F}@@brushed"],
29: [f"S: {SOHO}, {NP}",
     f"S: {SOHO} with black mourning ribbons on several doors and closed shutters, {NP}@@died"],
30: [f"C: snow | {SNOW} leaning over a big paper street map on a desk, marking it with a pencil",
     "D: d_snowmap | a simple street map with little black bars stacked at each house@@noticed"],
31: ["R: d_snowmap.png",
     "D: d_pump | the bars cluster around one water pump on Broad Street@@pump"],
32: [f"S: a Victorian brewery yard with big wooden barrels and its own small well with a bucket, {NP}",
     f"S: two different stickman brewery workers {F}, one in a green apron, one in a brown cap, happily raising mugs of beer@@beer"],
33: [f"C: snow | {SNOW} standing next to the old iron water pump on {SOHO}, pointing at it, determined face"],
34: [f"C: snow | {SNOW} watching as a stickman workman {F} in blue overalls removes the long handle from the iron water pump on {SOHO}",
     f"S: the old iron water pump on {SOHO} with its handle missing, {NP}@@nobody"],
35: ["R: n024_0_a.png", "R: n026_1_a.png@@smell"],
36: [f"S: the hazy summer sun blazing over {RIVER}, {NP}"],
# ---------------- chapter 3 ----------------
37: [f"S: a blazing sun over the rooftops and chimneys of 1858 London, heat haze, wilting flowers in a window box, {NP}",
     "D: d_thermo | an old thermometer in the red, summer 1858@@heat"],
38: [f"S: the River Thames very low in 1858 with wide muddy banks exposed, sludge drying and cracking in the sun, {NP}",
     f"S: close-up of grey-brown sludge baking on a muddy riverbank in the sun, flies buzzing, {NP}@@baked"],
39: [f"S: {RIVER}, green stink fumes rising off the water, {NP}",
     "D: d_greatstink | THE GREAT STINK, 1858@@Great"],
40: [f"S: {PARL}, green stink fumes drifting from the river towards it, {NP}"],
41: [f"S: {COMMONS} where different stickman members of Parliament {F} in black frock coats and top hats hold handkerchiefs to their noses",
     "R: n007_1_a.png@@curtains"],
42: [f"S: {COMMONS} where a stickman member of Parliament {F} in a grey top hat and a blue waistcoat faints onto a green leather bench"],
43: [f"S: different stickman members of Parliament {F} in top hats loading big trunks and papers onto a horse-drawn coach outside a "
     "gothic building, worried faces"],
44: [f"C: disraeli | {DIZ} giving a dramatic speech in {COMMONS}, one arm stretched out, disgusted face",
     "D: d_stygian | quote card: \"a Stygian pool, reeking with ineffable and intolerable horrors\" - Disraeli@@Stygian"],
45: [f"S: a dark gloomy underworld river from Greek myth with a ghostly ferryboat and a lantern, purple mist, {NP}"],
46: [f"S: {COMMONS} where different stickman members of Parliament {F} in top hats argue loudly, waving rolled-up papers",
     f"S: a dusty pile of old rolled-up building plans tied with red ribbon on a shelf, cobwebs, {NP}@@never"],
47: [f"C: disraeli | {DIZ} by a tall gothic window with green stink fumes drifting in, pinching his nose"],
48: [f"C: disraeli | {DIZ} holding up a document with a red wax seal in {COMMONS}, determined face",
     "R: d_18days.png@@passed"],
49: [f"S: a heavy wooden money chest overflowing with coins on a table in a Victorian office, {NP}",
     "R: n046_1_a.png@@someone"],
# ---------------- chapter 4 ----------------
50: [f"C: bazalgette | {BAZ} standing in a Victorian engineering office with drawing boards and rolled-up plans, friendly smile",
     f"C: bazalgette | close-up portrait of {BAZ}, proudly twirling the end of his moustache@@moustache"],
51: [f"C: bazalgette | {BAZ} unrolling a gigantic plan of London's sewers across a long table, excited face"],
52: ["D: d_oldsewers | old sewers run straight downhill into the river",
     "D: d_interceptors | new big tunnels run alongside the river and catch the old sewers@@intercepting"],
53: ["R: d_interceptors.png",
     "D: d_east | the waste flows east, away from the centre of London@@east"],
54: [f"S: {PUMPHALL} with a giant steam engine beam rocking up and down, steam puffing, {NP}",
     "D: d_lift | a pump lifts the waste up so it can flow on@@lift"],
55: [f"C: bazalgette | {BAZ} standing at the entrance of {TUNNEL}, arms wide open"],
56: ["D: d_miles | about 82 miles of giant sewers, about 1,100 miles of street sewers",
     f"S: {TUNNEL}, stretching far into the distance, {NP}@@eleven"],
57: [f"S: different stickman bricklayers {F} in flat caps and shirtsleeves laying bricks inside {TUNNEL}",
     "D: d_bricks | about 318 million bricks@@million"],
58: [f"C: bazalgette | {BAZ} holding up a grey lump of cement and inspecting it closely at a Victorian building site",
     "D: d_cement | Portland cement: it hardens when it's wet@@hardens"],
59: [f"S: a huge new stone river wall being built out into the Thames in the 1860s, cranes and wooden scaffolding, {NP}",
     "D: d_embankment | cutaway of the embankment: a road on top, a railway and a sewer hidden inside@@railway"],
60: [f"S: a stickman prince {F} in a red military coat with gold buttons and a feathered hat turning a big brass wheel in {PUMPHALL}",
     f"C: bazalgette | {BAZ} standing proudly beside a giant steam engine in {PUMPHALL}@@Crossness"],
61: [f"S: {PUMPHALL}, close-up of the colourful ornate ironwork and painted columns, {NP}",
     f"S: a grand Victorian pumping station building with tall chimneys and a fancy domed roof, like a palace, {NP}@@cathedral"],
62: ["R: n022_0_a.png", f"C: bazalgette | {BAZ} looking worried, holding a rolled-up plan, in {TUNNEL}@@proof"],
# ---------------- chapter 5 ----------------
63: [f"S: a poor crowded East End London street in 1866 with run-down houses, washing lines and grey sky, {NP}",
     "D: d_1866 | 1866: almost 4,000 deaths in the East End@@thousand"],
64: ["D: d_connected | a map of London: most of it green and safe, one area in the east still red"],
65: ["R: d_connected.png",
     f"S: an old Victorian water company reservoir, uncovered and murky, with iron pipes, {NP}@@water"],
66: [f"C: snow | {SNOW} with a small satisfied smile, arms crossed, in a doctor's study",
     "D: d_water_not_air | dirty water: YES. bad air: NO@@dirty"],
67: [f"B: {BYTE} on {MODERN} pointing at his own nose with one finger, ready to explain, friendly face",
     "D: d_smell | tiny smell molecules drifting into a nose@@molecules"],
68: ["D: d_bacterium | a cholera bacterium, a tiny comma-shaped living thing, under a magnifying glass",
     f"B: {BYTE} covering his mouth with one hand and pointing at a glass of brown water with the other, serious face@@mouth"],
69: [f"B: {BYTE} standing on {BRIDGE} holding his nose, shrugging",
     f"B: {BYTE} pushing away a glass of murky brown water with a horrified face@@sip"],
70: [f"B: {BYTE} leaning in towards the viewer with a raised finger, excited face"],
71: [f"S: different stickman Londoners {F} in Victorian clothes holding their noses and pointing angrily at the river"],
72: ["D: d_reason | what they thought: the smell kills. what really killed: the water"],
73: [f"B: {BYTE} standing on {BRIDGE} with a wry grin, shrugging with one thumb up"],
74: ["D: d_last | 1866: London's last big cholera outbreak"],
75: [f"B: {BYTE} standing on {MODERN}, looking down at a round iron manhole cover at his feet, curious face"],
# ---------------- chapter 6 ----------------
76: [f"S: a modern bathroom with a white flushing toilet and blue tiles, {NP}",
     "R: n056_1_a.png@@tunnels"],
77: ["D: d_flushpath | your toilet -> street pipe -> bigger sewer -> giant interceptor -> treatment works",
     f"S: a huge modern water treatment works with big round tanks of water beside a river, seen from above, {NP}@@Beckton"],
78: [f"S: a bird's-eye view of modern London stretching to the horizon with tall glass skyscrapers and the river, {NP}"],
79: [f"S: heavy rain pouring over modern London streets, puddles, umbrellas, {NP}",
     "D: d_overflow | heavy rain fills the old tunnels and the overflow spills into the river@@overflow"],
80: [f"S: a grey polluted river in 1957 London with oily water, old cranes and factories, {NP}",
     "D: d_dead | 1957: biologically dead@@dead"],
81: [f"S: a giant modern tunnel boring machine inside a huge round concrete tunnel deep underground, bright work lights, {NP}",
     "D: d_tideway | the Thames Tideway Tunnel: 25 km long, finished in 2025@@twenty-five"],
82: [f"S: {MODERN}, birds flying over the sparkling water, {NP}"],
83: [f"S: a group of grey seals resting on a muddy sandbank in the Thames estuary, {NP}",
     f"S: a small seahorse among green seaweed underwater in murky green water, {NP}@@Seahorses",
     f"S: a small grey shark swimming in murky green river water, {NP}@@sharks"],
84: ["R: n040_0_a.png", "R: n047_0_a.png@@people"],
85: [f"B: {BYTE} on {MODERN}, crouching beside a round iron manhole cover and tapping it, smiling"],
86: ["R: n014_1_a.png", "R: n017_1_a.png@@cards", "R: n034_0_a.png@@pump", "R: n007_1_a.png@@Curtains", "R: n050_1_a.png@@engineer"],
87: ["R: n039_0_a.png", "R: n040_0_a.png@@ignore"],
88: [f"B: {BYTE} looking curiously down at a round iron manhole cover on a modern street, finger on chin"],
89: [f"B: {BYTE} waving goodbye at the viewer on {MODERN}, big smile"],
}
PAUSE = {8: 0.6, 21: 0.6, 36: 0.6, 49: 0.6, 62: 0.6, 75: 0.6, 84: 0.6, 89: 0.6,
         6: 0.45, 14: 0.45, 18: 0.45, 25: 0.45, 32: 0.45, 42: 0.5, 69: 0.45, 73: 0.55, 88: 0.45}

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
    hook_line="Imagine you're standing on a bridge in London. It's the summer of 1858, and it's hot. Really hot.",
    summary=("In the summer of 1858, the River Thames smelled so bad that Parliament acted in 18 days. How London's river became "
             "a sewer, why people thought the smell itself could kill them, how John Snow traced cholera to a water pump, and how "
             "Joseph Bazalgette built a hidden world of tunnels out of 318 million bricks, which you can still flush into today."),
    bullets=["Why the Thames turned into London's toilet", "Michael Faraday's white-card test of the river",
             "Cholera, 'bad air' and John Snow's Broad Street pump", "The Great Stink and the 18-day law",
             "Joseph Bazalgette's sewers: 82 miles of tunnels and 318 million bricks", "The twist: the right fix for the wrong reason",
             "Where your flush goes today, and the river's comeback"],
    sources=[l[2:] for l in open(os.path.join(D, "script_review.md")).read().split("## Sources")[1].splitlines() if l.startswith("- ")],
    cta="Subscribe to ByteSized AI for more stories behind the everyday things around you. What should we explain next?",
    hashtags=["#history", "#london", "#greatstink", "#science", "#ByteSizedAI"],
    tags=["great stink", "great stink 1858", "joseph bazalgette", "london sewers", "history of london", "john snow cholera",
          "michael faraday thames", "victorian london", "history explained", "how sewers work"],
    categoryId=27)
script = dict(title="The Stink That Saved London", voice="chatterbox:michael_onyx40",
              notes="Owner picked 2026-12-28, script approved 2026-12-28. Same voice and pipeline as the microwave video.",
              segments=segs, meta=meta)
json.dump(script, open(os.path.join(D, "script.json"), "w"), indent=1)
words = sum(len(s["text"].split()) for s in segs)
new = sum(1 for s in segs for c in s["shots"] if c[0] in "SBCE")
cards = sorted({c.split("|")[0][2:].strip() for s in segs for c in s["shots"] if c.startswith("D:")})
print(len(segs), "segments,", words, "words |", new, "new images |", len(cards), "cards:", " ".join(cards))
