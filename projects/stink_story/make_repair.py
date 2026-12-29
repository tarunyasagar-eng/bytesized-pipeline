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
out = [dict(shots[i], prompt=p, neg_add=n) for i, (p, n) in FIX.items()]
json.dump(out, open(f"{D}/qshots_repair.json", "w"), indent=1)
print(len(out), "repair shots")
