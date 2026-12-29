"""Repair batch for the Great Stink images that failed the full-size review (2026-12-29). Writes qshots_repair.json.
Main failure in part 1: prompts that did not name the place drifted to clear blue rivers, countryside or desert, so every
fix restates the 1858 London setting and bans modern buildings."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
shots = {s["id"]: s for p in (1, 2) for s in json.load(open(f"{D}/qshots_part{p}.json"))}
F = "with dot eyes and a small mouth"
BYTE = "Byte (the only stickman in an orange cap and teal hoodie)"
BRIDGE = shots["n008_0"]["prompt"].split("shut and giving a thumbs-up on ")[1].split(", determined")[0]
RIVER = ("the murky brown River Thames in 1858 London, greenish-brown sludge on the muddy banks, old wooden barges "
         "and brick warehouses, hazy heat")
FARADAY = shots["n018_1"]["prompt"].split(" leaning")[0]
SNOW = shots["n027_1"]["prompt"].split("close-up portrait of ")[1].split(", thoughtful")[0]
BOAT = "on a small wooden steamboat on the murky greenish-brown River Thames in 1858 London, old brick warehouses and barges along the banks"
SOHO = "a narrow 1854 London street with brick houses"
# the white-bearded doctor came out with a human face twice: swap the beard for a moustache and monocle (same in both shots)
DOCS = (f"three different Victorian stickman doctors, each with a plain round white head, dot eyes and a small mouth, in top hats and black coats: "
        "one with a grey moustache and a monocle, one with round spectacles, one with a red cravat")
OLD = "modern buildings, skyscrapers, tower blocks, Tower Bridge, cars"
WATER = "clear water, blue water, blue river, sea, lake, desert, cactus, cacti, countryside, mountains"
FACE = "human face, realistic face, nose, skin colour, pink skin, wrinkles, beard"
FIX = {
 "n001_0": (f"{BYTE} leaning over the stone railing and looking down at the water, curious face, on {BRIDGE}", WATER + ", " + OLD),
 "n002_0": (f"close-up of {BYTE} with watery eyes pulling the collar of his teal hoodie up over his nose, disgusted face, "
            f"standing on {BRIDGE}", WATER + ", forest, trees"),
 "n002_1": (f"{BYTE} with his hoodie pulled over his nose, green stink lines in the air around him, miserable face, on {BRIDGE}",
            WATER + ", wooden bridge, " + OLD),
 "n003_0": (f"close-up of the murky brown water of the River Thames in 1858 London bubbling and thick with sludge, floating rubbish and "
            "old planks, a brick river wall and wooden barges behind, no people", WATER),
 "n004_0": (f"a crowded 1850s London street with tall brick houses, cobblestones, horse carts and gas lamps, six different stickman Londoners, "
            "each with a plain round white head, dot eyes and a small mouth, walking about: a man in a top hat and black coat, a woman in a blue "
            "bonnet and long grey dress, a boy in a flat cap, a woman in a white apron, a man in a brown bowler hat, a man in a green waistcoat",
            FACE + ", hair on women, giant character, stick figure without clothes, open mouth with teeth, " + OLD),
 "n005_0": ("a huge gothic stone parliament building with tall towers standing right on the riverbank of the murky brown River Thames in "
            "1858 London, old brick buildings and church spires around it, hazy summer sky, no people", OLD),
 "n007_2": ("a huge neat stack of red bricks piled high on a Victorian building site in 1860s London, wooden scaffolding, brick houses "
            "and chimneys behind, no people", OLD),
 "n008_0": (f"{BYTE} squeezing his nose shut between the finger and thumb of one hand and giving a thumbs-up with the other hand, "
            f"determined grin, on {BRIDGE}", "nose, big nose, drip, extra hand, missing hand, " + OLD),
 "n017_0": (f"{FARADAY} tearing a white card into small pieces with both hands, standing {BOAT}", WATER),
 "n017_1": ("small pieces of white card dropping into the murky brown water of the River Thames in 1858 London, the side of a wooden "
            "boat and old brick warehouses behind, no people", WATER),
 "n018_0": ("close-up of the murky brown water of the River Thames, a small white card fading out of sight just under the surface, "
            "the dark wooden side of a boat at the edge, no people", WATER + ", rocks, canyon"),
 "n018_1": (f"{FARADAY} leaning over the boat rail and staring down at the murky brown water in shock, {BOAT}", WATER),
 "n020_1": (f"{RIVER}, still brown and dirty, a dead fish floating, old church spires and smoky chimneys in the distance, no people",
            OLD + ", suspension bridge, towers"),
 "n022_0": ("a dark Victorian London street at night with a thick greenish fog swirling between the brick houses, gas lamps glowing, "
            "plain shop fronts with blank boards and no signs, no people", "text, letters, sign, lettering, shop sign, writing"),
 "n024_0": (f"{DOCS}, standing side by side and nodding together confidently in a wood-panelled room, all three facing the camera",
            FACE + ", faceless, blank face, missing eyes, missing mouth"),
 "n027_1": (f"head-and-shoulders close-up of {SNOW}, thoughtful face, in a Victorian doctor's study with bookshelves",
            "snow, winter, alley, mountains, full body"),
 "n028_1": (f"{DOCS}, waving their hands dismissively and turning away in a wood-panelled room, every face showing dot eyes and a small "
            "mouth", FACE + ", faceless, blank face, missing eyes, missing mouth"),
 "n034_1": (f"{SOHO}, an old black iron water pump post on the pavement with NO handle at all, only a bare round stump where the handle "
            "used to be and a spout, no people", "pump handle, lever, long handle, curved handle"),
}
BAZ = shots["n051_0"]["prompt"].split(" unrolling")[0]
CHAMBER = ("a grand Victorian debating chamber with green leather benches, dark carved wood panelling and tall gothic windows "
           "looking out over the murky brown river")
# MPs: each one described, all clean-shaven white round heads (beards and grey side hair came out as human faces)
MPS = ("five different stickman members of Parliament, each with a plain round white head, dot eyes and a small mouth, clean-shaven, "
       "in black frock coats: one in a tall top hat, one in a grey top hat, one bald with round spectacles, one in a brown waistcoat, "
       "one in a red cravat")
PUMP_HALL = ("the inside of a Victorian pumping station hall with huge iron columns painted green and red, ornate decorative ironwork, "
             "a giant beam engine with a huge iron beam high overhead and tall vertical pistons, brass railings")
MODERN = "a modern riverside path along the clean blue River Thames in London, modern glass buildings and trees, sunny day"
FIX2 = {
 "n038_1": ("close-up of grey-brown sludge baking and cracking on the muddy bank of the murky brown River Thames in 1858 London, flies "
            "buzzing, old brick warehouses in the hazy background, no people", WATER),
 "n041_0": (f"{CHAMBER}, where {MPS} sit on the benches holding white handkerchiefs to their noses, every face visible",
            FACE + ", headless, stick figure without body, giant head, faceless"),
 "n043_0": (f"{MPS.replace('five', 'four').replace(', one in a red cravat', '')} loading big trunks and papers onto a horse-drawn "
            "coach outside a gothic stone building in 1858 London, worried faces", FACE + ", grey hair, sideburns"),
 "n046_0": (f"{CHAMBER}, where {MPS} argue loudly, waving rolled-up papers", FACE + ", faceless"),
 "n049_0": ("a heavy wooden money chest overflowing with plain round gold coins on a table in a Victorian office in 1858 London, "
            "the coins have no symbols on them, no paper money, no people", "dollar sign, $, banknotes, paper money, symbols, text"),
 "n050_1": (f"head-and-shoulders close-up of {BAZ}, proudly twirling the end of his "
            "moustache, in a Victorian engineer's office with rolled plans on the shelves", "pipe, smoking, countryside, gravestones, trees"),
 "n051_0": (f"{BAZ} standing beside a long wooden table and unrolling a gigantic plan of London's sewers across it, excited face, "
            "he is the only person in the room, a Victorian office with bookshelves",
            "other people, crowd, standing on the table, human face"),
 "n059_0": ("a huge new stone river wall being built out into the murky Thames in 1860s London, old wooden cranes and derricks, "
            "wooden scaffolding, brick buildings and church spires behind, no people", "tower crane, steel crane, modern crane, " + OLD),
 "n060_1": (f"{BAZ} standing proudly beside a giant beam engine in {PUMP_HALL}",
            "railway locomotive, train, steam train, wheels, chimney on engine"),
 "n061_1": ("a grand Victorian pumping station building with tall brick chimneys and a fancy domed roof, like a palace, among brick "
            "houses on the flat marshes of 1860s East London, no people", "desert, hills, wooden shacks, wild west"),
 "n065_1": ("an old uncovered Victorian water company reservoir in 1866 East London, a big open brick-lined pond of murky water with "
            "iron pipes running into it, brick houses and chimneys behind, no people",
            "water tower, text, letters, sign, label, writing"),
 "n068_1": (f"{BYTE} covering his mouth with one hand and pointing at a glass of murky brown water on a table with the other, serious "
            f"face, on {MODERN}", "forest, trees in foreground, holding the glass"),
 "n069_1": (f"{BYTE} pushing away a glass of murky brown water on a table with a horrified face, on {MODERN}", "forest"),
 "n070_0": (f"{BYTE} leaning in towards the viewer with a raised finger, excited face, on {MODERN}", "forest, rocks"),
 "n079_0": ("heavy rain pouring over a modern London street, big puddles and water rushing into a drain in the kerb, wet pavements "
            "and parked cars, no people", "umbrellas, people, pedestrians"),
 "n081_0": ("a giant modern tunnel boring machine inside a huge round concrete tunnel deep underground, bright work lights, "
            "no people at all", "people, workers, men, figures, hard hats"),
}
FIX3 = {  # third pass: still failing after repair 1/2 (seed 4242)
 "n001_0": (f"one single lone stickman, {BYTE}, standing alone in the middle of {BRIDGE}, both hands on the stone railing, "
            "leaning forward to look down at the river, curious face, nobody else on the bridge",
            WATER + ", " + OLD + ", two people, second person, duplicate, twins, clone, two stickmen, crowd"),
 "n049_0": ("a pile of bulging brown cloth money sacks tied with string beside tall neat stacks of gold coins seen from the side, "
            "on a wooden desk in a Victorian office in 1858 London, bookshelves and a window behind, no people",
            "dollar sign, $, symbols on coins, letters, text, numbers, writing, treasure chest, paper money"),
}
mk = lambda fix: [dict(shots[i], prompt=p, neg_add=n) for i, (p, n) in fix.items()]
json.dump(mk(FIX), open(f"{D}/qshots_repair1.json", "w"), indent=1)
json.dump(mk(FIX2), open(f"{D}/qshots_repair2.json", "w"), indent=1)
json.dump(mk(FIX3), open(f"{D}/qshots_repair3.json", "w"), indent=1)
json.dump(mk(FIX) + mk(FIX2), open(f"{D}/qshots_repair.json", "w"), indent=1)
print(len(FIX), "+", len(FIX2), "repair shots")
