"""Revision 3 of "What If the Moon Disappeared Tonight?" (owner 2026-12-14/15).
Owner feedback on the first cut: cold open too cold (start with "Imagine", livelier lines); remove the dung beetles,
corals and crabs and use awe-inspiring material instead; no sudden contrast jumps; audio and pictures in sync; more scenes;
then "approved, extend it to 10 minutes".
Each segment: (chapter or None, text, pause, images). Unchanged lines come from script_v1.json by index ("K", i).
Image codes:
  "R: file.png"            reuse an already reviewed image (camera variants as "file~close.png" crops, zoomcrop.py)
  "S:/B:/C: nova |/E:/D:"  new image, as in make_script.py (E = edit of the previous new image in this segment)
  "...@@word"              start that image on the first matching spoken word (build_edit_long.py sync)
plan_v3.py turns this into qshots_v3.json (new images only) and picks.json once the voiceover exists."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
from shots_v2 import F, BYTE, NOVA, TOWN, HILL, BED, OBS
V1 = json.load(open(os.path.join(D, "script_v1.json")))["segments"]
def K(i): return ("K", i)
GARDEN = "a back garden at night with a wooden fence, a big tree, flowers and a lit cosy house with an open back door"
FUNDY = "the Bay of Fundy in Canada with tall red sandstone cliffs and tree-topped flowerpot rock pillars standing in the sea"
MSM = "Mont-Saint-Michel, a small rocky island in the sea topped by a medieval stone abbey with one tall spire"
ARCTIC = "the frozen Arctic Ocean in the winter polar night"
LUNAR = "grey dusty cratered ground of the Moon under a black sky"

SEG = [
# ---------------- cold open ----------------
("Cold open", "Imagine you step outside tonight, look up... and the Moon is gone.", 0.45,
 [f"B: {BYTE} stepping out of the back door into {GARDEN}, looking up at a huge bright full Moon, curious face",
  "E: same scene and camera, the Moon is gone, only stars in a dark sky, the character looks up with a shocked open mouth@@gone"]),
(None, "No explosion. No flash. Not a single crumb of rock. Just an empty patch of sky where it used to be.", 0.4,
 ["R: c000_0_a.png", "R: c001_0_a.png@@crumb", "R: c001_0_a~close.png@@empty"]),
(None, "Tomorrow morning, the sun still rises. The birds still sing. Everything seems totally fine.", 0.35,
 ["R: c002_1_a.png", "S: two little songbirds singing on a blossoming branch outside a sunny window, the seaside town and sea behind in morning light, no people@@birds",
  "R: c002_0_a.png@@everything"]),
(None, "And that's exactly what makes it so creepy.", 0.5, ["R: c003_0_a.png", "R: c003_0_a~close.png@@creepy"]),
(None, "Because that pale light you barely notice is quietly holding a huge part of your world together.", 0.35,
 ["R: c004_1_a.png", "R: d_strings.png@@holding"]),
(None, "So what actually changes? Tonight? Next week? In ten thousand years?", 0.35, ["R: d_timeline.png", "R: c044_0_a.png@@ten"]),
(None, "You'll watch tides taller than a house shrink away, lions wait for the dark, and a whole planet start to wobble.", 0.35,
 [f"S: {FUNDY} at high tide, the sea surging high up the cliffs and around the rock pillars, dramatic evening light, no people@@tides",
  "R: c006_1_a.png@@lions", "R: c052_1_a.png@@planet"]),
(None, "So let's switch off the Moon... and find out.", 0.5,
 [f"B: {BYTE} on {HILL} at night with his hand on a big old-fashioned lever switch on a wooden post, a huge full Moon above, the town lights below, cheeky grin",
  "E: same scene and camera, the lever is pulled down and the Moon is gone, only stars, the sky much darker@@find"]),
# ---------------- chapter 1 ----------------
("Chapter 1: The first dark night", "The first thing you'd notice? The dark.", 0.4, ["R: c008_0_a.png", "R: c008_1_a.png@@dark"]),
K(9), K(10), K(11),
(None, "But here's a strange bonus. Every clear night becomes a perfect night for stars.", 0.35,
 ["S: a dark countryside hill with one lone tree at night under a sky packed with thousands of bright stars, no Moon, no people@@perfect"]),
(None, "Far from the cities, with no moonlight washing out the sky, the Milky Way would blaze overhead. Thousands of stars, the glow of our own galaxy, and shooting stars streaking past.", 0.35,
 ["S: a dark mountain valley at night with the faint orange glow of a distant city on the horizon, a calm lake and pine trees, starry sky, no people",
  "S: the glowing Milky Way arching across the whole night sky over dark mountains and a still lake reflecting the stars, no people@@milky",
  f"B: {BYTE} lying on a picnic blanket on the grass at night, looking up in amazement at a sky full of stars and the Milky Way@@thousands",
  "S: three bright shooting stars streaking across a starry night sky over a dark pine forest, no people@@shooting"]),
(None, "And on the darkest nights, the planet Venus can shine so brightly it casts a faint shadow.", 0.4,
 ["S: the planet Venus as a brilliant white point of light low in a dark starry sky over a quiet desert, no people",
  "S: a faint soft shadow of a tall cactus on pale desert sand at night, lit only by one brilliant star-like point in the sky, no people@@shadow"]),
(None, "But not everyone's happy. The first people to really panic? Astronomers.", 0.35, ["R: c012_0z.png", "R: c012_0_a.png@@panic"]),
K(13), K(14),
(None, V1[15]["text"], V1[15]["pause"], ["R: c015_0_a.png", "R: c015_0_a~close.png@@footprint"]),
(None, V1[16]["text"], V1[16]["pause"], ["R: c016_0_a.png", "R: c016_0_a~close.png@@goodbye"]),
K(17),
(None, "And total eclipses only happen because of a wild coincidence. The Sun is about four hundred times wider than the Moon... but also about four hundred times farther away.", 0.35,
 ["S: a total solar eclipse high in a dark daytime sky, a black disc ringed by a glowing white corona, over quiet green hills, no people",
  "R: d_400.png@@sun"]),
(None, "So from here, they look exactly the same size. Lose the Moon, and you lose the most perfect show in the sky.", 0.4,
 [f"B: {BYTE} wearing dark eclipse glasses on a grassy hill in eerie twilight, looking up at a total solar eclipse in amazement",
  "S: the same total solar eclipse close up, a perfect black disc and a shimmering white corona with pink flares, dark sky, no people@@lose"]),
(None, V1[18]["text"], V1[18]["pause"], ["R: c018_0_a.png", "R: c018_0_a~close.png@@ocean"]),
# ---------------- chapter 2 ----------------
("Chapter 2: The tides shrink", V1[19]["text"], V1[19]["pause"], ["R: c019_1_a.png", "R: c019_2_a.png@@pulls", "R: d_bulge.png@@tides"]),
K(20), K(21),
(None, "Now picture the Bay of Fundy in Canada. It has the biggest tides on the planet.", 0.35,
 [f"S: {FUNDY} at high tide on a bright day, deep blue water, seabirds in the sky, no people",
  "S: a wide view across an enormous bay between red cliffs and green forested hills at sunset, the tide flooding in, no people@@biggest"]),
(None, "Twice a day, about a hundred billion tonnes of seawater rush in and out. That's more than the flow of every river on Earth put together.", 0.35,
 ["S: a huge rush of tidal seawater pouring into a narrow red-cliffed bay, fast swirling currents and white foam, no people",
  "R: d_rivers.png@@more"]),
(None, "The water climbs as high as a four-storey building. Boats that float at breakfast are sitting on the mud by lunch.", 0.4,
 ["R: d_storeys.png",
  "S: a fishing wharf with very tall wooden pilings at high tide, the water almost at the top of the wharf, colourful fishing boats floating, morning light, no people@@boats",
  "R: c024_0_a.png@@sitting"]),
(None, "In France, the sea races around the island abbey of Mont-Saint-Michel so fast that people say it comes in like a galloping horse.", 0.35,
 [f"S: {MSM}, surrounded by wide shining wet sand flats at sunrise, no people",
  f"S: the tide racing across wide sand flats toward {MSM}, a long fast line of foaming water, no people@@races",
  f"S: a white horse galloping through shallow foaming sea water across wet sand flats, spray flying, {MSM} in the distance, no people@@galloping"]),
(None, "Without the Moon, those giant tides would shrink dramatically. The racing water, the boats on the mud... mostly a memory.", 0.4,
 [f"S: {FUNDY} with a calm gentle sea and only small ripples around the rock pillars, grey quiet light, no people",
  "R: d_tide_bars.png@@racing"]),
(None, "People even turn those tides into electricity. In France, a dam across the River Rance has been making power from the tide since nineteen sixty-six.", 0.35,
 ["S: a long low concrete tidal power dam across a wide river estuary in Brittany, seawater churning through its open gates, a road along the top, old stone town on the shore, no people",
  "S: inside a tidal power dam, a huge underwater turbine spinning fast in rushing green seawater, bubbles and light beams, no people@@power"]),
(None, "South Korea's Sihwa Lake plant is even bigger. But without the Moon, machines like these would barely turn.", 0.4,
 ["S: a very long sea wall with a modern tidal power station between a wide calm lake and the open sea, tall city towers far away, sunny day, no people",
  "S: a huge underwater turbine standing almost still in calm dim water, a few small fish swimming past, no people@@barely"]),
K(27), K(28),
(None, "So without the Moon, the coast changes. But some of the most amazing changes... happen in the dark.", 0.5,
 ["S: a dark rocky coast at night under a starry sky with no Moon, gentle waves on the rocks, the lighthouse far away, no people",
  "S: a dark calm ocean at night under the stars, a faint mysterious glow deep beneath the water, no people@@dark"]),
# ---------------- chapter 3 ----------------
("Chapter 3: Life on Moon time", "Picture the Arctic in winter. The sun doesn't rise for months.", 0.4,
 [f"S: {ARCTIC}, sea ice floes and a snowy coast under a starry sky with green northern lights, no people",
  "S: the dark Arctic horizon at midday in winter, only a faint deep-blue glow, snow and sea ice, no sun, no people@@sun"]),
(None, "And in that endless night, billions of tiny sea creatures rise and sink through the ocean... following the Moon.", 0.4,
 ["S: underwater in the dark Arctic Ocean, a vast cloud of billions of tiny glowing sea creatures like sparkling dust drifting in the deep blue, no people",
  "S: underwater looking up at a bright full Moon shining down through a gap in the sea ice, its light beams reaching a sparkling cloud of tiny glowing creatures, no people@@following"]),
(None, "When the Moon is bright, they dive deep to hide from hungry fish. When it fades, they drift back up. A migration the size of an ocean.", 0.4,
 ["R: d_plankton.png",
  "S: a school of silver Arctic cod hunting in dark water lit by moonbeams, a sparkling cloud of tiny glowing creatures sinking away below them, no people@@hungry",
  "S: the dark Arctic Ocean seen from high above at night, stretching to the horizon between floating sea ice, faint glowing patches under the surface, no people@@migration"]),
(None, "No Moon... and that giant underwater dance loses its beat.", 0.5,
 ["S: underwater in the pitch-dark Arctic Ocean, the cloud of tiny glowing creatures scattered and drifting every which way, no light from above, no people"]),
(None, "Those tiny creatures feed the fish. The fish feed the seals. And the seals feed the polar bears. Pull out the Moon... and the whole chain could feel it.", 0.45,
 ["S: a school of silver Arctic cod swimming under the sea ice in dark blue water, no people",
  "S: a grey seal resting on a floating ice floe in the Arctic night under the stars, no people@@seals",
  "S: a polar bear walking across the sea ice at night under a starry sky with green northern lights, no people@@polar",
  "S: the same kind of wide Arctic sea ice at night with no Moon, dark and empty, no people@@pull"]),
K(36), K(37), K(38), K(39), K(40), K(41), K(42), K(43), K(44),
# ---------------- chapter 4 ----------------
K(45), K(46), K(47), K(48), K(49), K(50),
(None, "Over the last few million years, its tilt has swung between about fifteen and forty-five degrees.", 0.4,
 ["S: the planet Mars in space tilted steeply on its axis, its white polar cap leaning far to one side, black space and stars",
  "R: c050_0_a~close.png@@forty"]),
K(51), K(52), K(53), K(54), K(55), K(56),
# ---------------- chapter 5 (new, owner 2026-12-15: extend to about 10 minutes) ----------------
("Chapter 5: Our window to space", "Now think about what the Moon has done for people.", 0.4,
 [f"B: {BYTE} on {HILL} at night looking through the big brass telescope at a bright full Moon, the town lights below"]),
(None, "For thousands of years, it was the only other world you could actually see. Mountains, plains and craters... right there, with your own eyes.", 0.35,
 ["S: ancient standing stones on a grassy hilltop at night under a bright full Moon, no people",
  "S: the full Moon's face filling the frame, dark grey plains and bright rayed craters in sharp detail, black sky@@mountains"]),
(None, "In sixteen oh nine, Galileo pointed a telescope at the Moon and saw mountains and craters.", 0.35,
 [f"S: Galileo, a stickman astronomer {F} with a grey beard, a dark red Renaissance robe and a black cap, looking through a long wooden telescope from a stone balcony in an old Italian town at night, a bright Moon above",
  "E: same scene and camera, the character turns toward the viewer, amazed, pointing up at the Moon@@mountains"]),
(None, "The sky wasn't smooth and perfect after all. It was full of other places. Real worlds, made of rock, like ours.", 0.4,
 [f"S: {LUNAR}, tall jagged mountains and deep craters, the blue Earth rising over the horizon, no people",
  "S: a red rocky alien planet landscape with towering mountains, sand dunes and a pale pink sky, no people@@real"]),
(None, "In nineteen sixty-eight, astronauts circling the Moon photographed the Earth rising over its grey horizon. That one picture changed how people saw our fragile planet.", 0.4,
 ["S: the blue and white Earth rising over the grey cratered horizon of the Moon, seen from lunar orbit, black space",
  "S: an old printed photograph of the Earth rising over the Moon's horizon lying on a wooden table beside a mug of tea, warm lamp light, no people@@changed"]),
(None, "Then, in nineteen sixty-nine, two people walked on it. Hundreds of millions of people watched it happen.", 0.35,
 [f"S: two different stickman astronauts {F} on {LUNAR}, one with a red stripe on his white spacesuit and one with a blue stripe, round clear helmets showing their white round heads, a lunar lander behind them, the Earth in the black sky",
  "S: a cosy nineteen-sixties living room at night, an old wooden box television showing a grey picture of the Moon's surface, a sofa and a lamp, no people@@hundreds"]),
(None, "The race to get there pushed rockets, computers and satellites forward at an incredible speed.", 0.35,
 ["S: a giant white rocket lifting off from a launch tower with roaring fire and huge billowing clouds of smoke, blue sky, no people",
  "S: a satellite with golden body and big blue solar panels orbiting high above the blue Earth, seen from space@@satellites"]),
(None, "And now, people are getting ready to go back. This time, to stay.", 0.4,
 [f"S: a futuristic Moon base with white domes, solar panels and a small rover on {LUNAR}, the Earth in the sky, no people"]),
(None, "Without a Moon, there's no obvious first stop in space. No giant leap. Maybe no space race at all.", 0.45,
 ["S: an empty rocket launch pad at night under a starry sky with no Moon, quiet and still, no people",
  "R: c015_0_a.png@@giant"]),
(None, "And there's something else up there. A history book. With no wind, no rain and no oceans, the Moon never erases anything.", 0.35,
 [f"S: {LUNAR}, perfectly still, sharp-edged craters of every size in harsh sunlight, long black shadows, no people",
  "R: d_no_weather.png@@wind"]),
(None, "Every crater on its face is a hit from space, kept almost perfectly for billions of years.", 0.35,
 ["S: a fiery meteor streaking down toward the grey cratered surface of the Moon, a bright flash and dust flying where it hits, black sky, no people",
  "S: a close view of overlapping craters of many sizes on the grey Moon's surface, crisp shadows, black sky, no people@@kept"]),
(None, "Apollo astronauts brought back three hundred and eighty-two kilograms of Moon rock.", 0.35,
 ["S: grey Moon rocks of many sizes laid out on white trays inside a clean science lab with glove boxes and steel cabinets, no people"]),
(None, "One of those rocks, from Apollo fourteen, even holds a tiny piece that may have come from Earth itself.", 0.35,
 ["S: a grey Moon rock on a white tray under a magnifying lamp in a clean science lab, microscopes and glass jars around, no people",
  "S: an extreme close-up of a grey Moon rock with one small pale sparkling crystal chip embedded in it, glowing softly, dark background@@tiny"]),
(None, "Blasted off our planet around four billion years ago, and kept safe on the Moon. Earth's oldest rocks have mostly been melted or washed away. The Moon kept a copy.", 0.4,
 ["S: a huge asteroid smashing into the young Earth, blasting glowing rocks up into a dark sky, lava fields, no people",
  "S: a small dark rock fragment tumbling through space toward the big grey Moon, the young Earth glowing behind, seen from space@@kept",
  "R: c066_0_a.png@@moon"]),
(None, "Next time you see a thin crescent Moon, look closely at the dark part. It's faintly glowing.", 0.35,
 [f"S: a thin bright crescent Moon low over {TOWN} at dusk, the rest of the Moon's disc faintly visible as a soft grey glow, no people",
  "S: a close view of a thin bright crescent Moon in a deep blue twilight sky, the dark part of the Moon softly glowing grey, no people@@glowing"]),
(None, "That's sunlight bouncing off the Earth, hitting the Moon, and coming back to you. Leonardo da Vinci figured that out five hundred years ago.", 0.35,
 ["R: d_earthshine.png",
  f"S: Leonardo da Vinci, a stickman artist {F} with a long white beard and a dark red cap, sketching a crescent Moon by candlelight at a wooden desk covered in drawings of circles with no writing, an arched window showing the crescent Moon@@leonardo"]),
(None, "You're literally seeing Earth's reflection. Lose the Moon, and you lose that mirror too.", 0.45,
 ["S: the thin crescent Moon with its dark side glowing in earthshine, the bright blue Earth shining in the foreground, seen from space",
  "R: c001_0_a.png@@lose"]),
# ---------------- chapter 6 ----------------
("Chapter 6: Would we be here?", "Which leaves the biggest question of all. Would you even be here?", 0.5,
 ["R: c057_0_a.png", "R: c057_0z.png@@would"]),
K(58), K(59),
(None, "And right after it formed, the Moon was so close it would have looked more than ten times wider in your sky. A whole day lasted just a few hours.", 0.4,
 ["S: a gigantic Moon filling a big part of the sky above a young volcanic Earth landscape with glowing lava rivers and a dark steaming sea, no people",
  "S: the young Earth spinning fast with swirling clouds and red-hot cracks, a huge nearby Moon beside it, seen from space@@whole"]),
(None, "Its tides would have been enormous, sweeping far inland.", 0.4,
 ["S: enormous tidal waves surging far over a barren young volcanic coastline under a gigantic Moon, steam rising, no people"]),
K(60), K(61), K(62), K(63), K(64), K(65), K(66),
(None, "And part of it was probably once a piece of the Earth itself.", 0.5,
 ["R: c059_0_a.png", "R: c066_0_a.png@@earth"]),
K(67),
]

# unchanged lines: v1 text + reviewed images; Qwen camera edits become crops of their root (no colour/contrast jumps)
CAM = {"c009_2": "c009_1_a~close", "c011_1": "c011_0_a~close", "c016_1": "c016_0_a~close", "c018_1": "c018_0_a~close",
       "c026_1": "c026_0_a~close", "c030_1": "c030_0_a~close", "c032_1": "c032_0_a~close", "c035_2": "c035_1_a~close",
       "c036_1": "c036_0_a~close", "c037_2": "c037_1_a~close", "c039_2": "c039_0_a~close", "c040_1": "c040_0_a~close",
       "c044_1": "c044_0_a~close", "c044_2": "c044_0_a~right", "c050_1": "c050_0_a~close", "c052_2": "c052_1_a~close",
       "c052_3": "c052_1_a~right", "c054_1": "c054_0_a~close", "c058_1": "c058_0_a~close", "c059_2": "c059_0_a~close",
       "c062_1": "c062_0_a~close", "c063_2": "c063_0_a~close", "c065_1": "c065_0_a~close"}
P1 = json.load(open(os.path.join(D, "picks_v1.json")))
MORE = {42: ["R: c041_0_a~right.png@@dates"], 48: ["R: c050_0_a.png@@planets"], 49: ["R: c052_1_a.png@@forty"],
        56: ["R: c054_0_a.png@@twenty"], 64: ["R: c062_0_a.png@@hundreds"]}   # long diagram-only lines get a second picture
# a chapter card over a diagram's own title collided (v3 render, 2:15); chapter 4 opens on a picture, the tilt diagram moves on a line
OVERRIDE = {9: ["R: c009_1_a.png", "R: d_bounce.png@@bouncing", "R: c009_1_a~close.png@@four"], 45: ["R: c054_0_a.png", "R: c054_0_a~close.png@@about"], 46: ["R: d_tilt.png", "R: d_seasons.png@@seasons", "R: c046_1_a.png", "R: c046_2_a.png"]}
def kept(i):
    if i in OVERRIDE: return OVERRIDE[i]
    out = []
    for f in P1[f"g{i+1:03d}"]:
        sid = f.rsplit("_", 1)[0]
        out.append("R: " + (CAM[sid] + ".png" if sid in CAM else f))
    return out + MORE.get(i, [])
segs = []
for x in SEG:
    if x[0] == "K":
        v = V1[x[1]]; segs.append({"text": v["text"], "pause": v["pause"], "shots": kept(x[1]), **({"ch": v["ch"]} if v.get("ch") and x[1] in (45, 65) else {})})
    else:
        c, t, p, s = x; segs.append({"text": t, "pause": p, "shots": s, **({"ch": c} if c else {})})
old = json.load(open(os.path.join(D, "script_v1.json")))
meta = old["meta"]
meta.update(
    hook_line="Imagine you step outside tonight, look up... and the Moon is gone.",
    summary=("A what-if journey through a world with no Moon: blazing starry nights, laser mirrors that stop answering, the end of "
             "eclipses, the giant tides of the Bay of Fundy and Mont-Saint-Michel shrinking away, an ocean-sized Arctic migration that "
             "loses its beat, lions loving the dark, a wobbling planet, the Moon's history book of craters and a chip of ancient Earth, "
             "and the question of whether we'd even be here."),
    bullets=["The first dark night: blazing stars, silent lasers, no more eclipses",
             "The biggest tides on Earth, and why they'd shrink", "Life on Moon time: the Arctic's moonlight migration, lions and turtles",
             "The big wobble: Earth's tilt and seasons", "Our window to space: Galileo, Apollo and the Moon's history book",
             "Where the Moon came from, and why it's slowly leaving"])
meta["sources"] = [s for s in meta["sources"] if "dung beetles" not in s and "coral" not in s] + [
    "NOAA Ocean Service and Bay of Fundy Tourism: Bay of Fundy tides (about 100 billion tonnes per tide; range up to 16 m)",
    "Mont-Saint-Michel tide information (Centre des monuments nationaux)",
    "EDF: La Rance tidal power station (1966); K-water: Sihwa Lake tidal power station",
    "Last et al. (2016), Current Biology: Moonlight drives ocean-scale mass vertical migration of zooplankton during the Arctic winter",
    "NASA: Why total solar eclipses happen (the Sun is about 400 times wider and about 400 times farther away)",
    "Galileo Galilei, Sidereus Nuncius (1610)",
    "Bellucci et al. (2019), Earth and Planetary Science Letters: Terrestrial-like zircon in a clast from an Apollo 14 breccia",
    "Leonardo da Vinci, Codex Leicester (c. 1510): earthshine",
    "Canup (2004), Icarus: Simulations of a late lunar-forming impact"]
meta["tags"] = [t for t in meta["tags"] if "beetle" not in t] + ["bay of fundy", "earthshine", "apollo 14"]
script = dict(title=old["title"], voice=old["voice"], notes="Revision 3 (owner 2026-12-14/15): Imagine cold open, awe material, ~10 min.",
              segments=segs, meta=meta)
json.dump(script, open(os.path.join(D, "script.json"), "w"), indent=1)
words = sum(len(s["text"].split()) for s in segs)
new = sum(1 for s in segs for c in s["shots"] if c[0] in "SBCE")
print(len(segs), "segments,", words, "words, ~", round(words / 172, 1), "min at the v1 pace |", new, "new images")
with open(os.path.join(D, "script_review.md"), "w") as f:
    f.write(f"# {script['title']} (revision 3)\n\n{words} words, about {round(words / 172, 1)} minutes\n\n")
    for s in segs:
        if s.get("ch"): f.write(f"\n## {s['ch']}\n\n")
        f.write(s["text"] + "\n\n")
    f.write("\n## Sources\n\n" + "\n".join("- " + x for x in meta["sources"]) + "\n")
