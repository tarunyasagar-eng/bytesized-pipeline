"""Movie-style shot plan for the Moon video (owner 2026-12-12: more scenes, continuity of characters and look).
Cast (owner 2026-12-12): only characters the script demands; anyone who recurs keeps one fixed look.
  Byte   - the viewer's "you"; cast/byte1_ref.png (code B)
  Nova   - the astronomer, the only other recurring person (lines 12, 14, 51); cast/nova_ref.png (code C: nova)
  One-off people (surfer, professor, the family with the calendar) appear in a single shot only.
  The first draft's Gramps and two/three-character scenes were removed at the owner's request (see OVERRIDES).
Recurring places: the seaside town, the hilltop with the telescope, Byte's bedroom, Gramps's farm, Nova's observatory,
the rocky beach, Byte's kitchen. Everything else is an empty scene ("no people") or a diagram card (D)."""
F = "with dot eyes and a small mouth"
BYTE = "Byte (the only stickman in an orange cap and teal hoodie)"
NOVA = f"Nova, a stickman girl {F}, a purple ponytail, round glasses, a mint green zip-up hoodie over a short grey skirt, and white sneakers"
GRAMPS = f"Gramps, an old stickman {F}, a grey beard, a brown buttoned cardigan, khaki trousers and a brown flat cap"
BN = f"Byte, a stickman {F} in an orange cap and teal hoodie, and {NOVA}"
BG = f"Byte, a stickman {F} in an orange cap and teal hoodie, and {GRAMPS}"
TRIO = f"Byte, a stickman {F} in an orange cap and teal hoodie, {NOVA}, and {GRAMPS}"
TOWN = "a quiet seaside town with stone houses, a small harbour with fishing boats and a plain white lighthouse"
HILL = "a grassy hilltop above the seaside town with a wooden bench and a big brass telescope on a tripod"
BED = "a cosy bedroom with a bed with a blue quilt, a bookshelf, a desk with a lamp, plants and a big window over the seaside town"
FARM = "a farm with a dirt path between wooden fences, an old red barn and a farmhouse with one lit window"
OBS = "a domed observatory room with a giant white telescope, computer desks with screens showing only simple shapes, star charts with no writing"
BEACH = "a rocky beach below the seaside town with tide pools, seaweed, wet sand and the white lighthouse in the distance"
KITCHEN = "a warm kitchen with wooden cabinets, a round wooden table, a window with plants and a big paper wall calendar with blank pages"
SHOTS = {
0: [f"S: {TOWN} at night under a huge bright full Moon, silver light on the rooftops and the sea, no people",
    f"S: {HILL} at night under a bright full Moon, the town lights below, no people",
    "E: same scene and camera, the Moon is gone, only stars, everything much darker"],
1: ["S: a dark starry night sky over the seaside town with an empty round gap where the Moon used to be, no people",
    f"S: {TOWN} at night with no Moon, only faint starlight, dark rooftops and a calm black sea, no people"],
2: [f"B: {BYTE} waking up and stretching in {BED}, morning sunlight through the window, happy face",
    f"B: {BYTE} opening the curtains of the big window in {BED}, a sunny morning over the seaside town, smiling"],
3: [f"B: {BYTE} frozen mid-yawn at the window of {BED}, looking worried at the viewer, morning sunlight"],
4: ["D: d_strings | the Earth with the Moon beside it, thin lines from the Moon to small icons: waves, a calendar, a beetle, a tilted axis",
    f"S: {TOWN} in the evening under a big pale Moon, the tide out in the harbour, boats resting on the sand, no people"],
5: ["D: d_timeline | a long arrow timeline with four stops: tonight, next week, years, 10,000+ years"],
6: ["D: d_teaser | three icons side by side: a lion silhouette at night, a dung beetle rolling a ball, a tilted wobbling Earth",
    "S: a lion resting in tall golden grass at dusk on the African savanna, acacia trees behind, no people"],
7: [f"C: byte_nova | {BN} on {HILL} at dusk, Nova adjusting the telescope and Byte waving at the viewer, the town below"],
# chapter 1
8: [f"C: gramps | {GRAMPS} standing at the gate of {FARM} at night with no Moon, squinting into the dark, starlight only",
    f"S: {FARM} at night with no Moon, the path almost invisible, one lit window, no people"],
9: ["D: d_bounce | the Sun on the left, light rays hitting the Moon and bouncing down to a small Earth, label 'about 400,000x dimmer'",
    f"S: {FARM} on a full-moon night, the path and fences lit silver by moonlight, long soft shadows, no people"],
10: [f"C: gramps | {GRAMPS} walking down the dirt path of {FARM} on a bright moonlit night, easy to see, calm face",
     f"C: gramps | {GRAMPS} on the same dirt path of {FARM} on a pitch-dark night with no Moon, holding up an old lantern, the lantern is the only light, worried face"],
11: [f"S: the main street of {TOWN} at night, glowing street lamps, lit shop windows with no writing, cafe tables, no people",
     "E: same scene and camera, a little closer, the street lamps glowing brighter"],
12: [f"C: nova | {NOVA} at her desk in {OBS} at night, jumping up with a shocked face"],
13: ["S: a big observatory dome on a mountain at night shooting a thin green laser beam straight up into the starry sky, no people",
     "S: grey dusty lunar ground with a small flat metal mirror panel of little round reflectors sitting in the dust, black sky with the Earth, no people"],
14: [f"C: nova | {NOVA} in {OBS} staring at a computer screen showing a flat empty line, confused face",
     "S: the green laser beam shooting from the observatory into a starry sky where the Moon should be, nothing there, no people"],
15: ["S: grey dusty lunar ground with a single boot footprint and a small flag pole with a blank white flag, black sky with the Earth in it, no people",
     "E: same scene and camera, the ground fading away into empty black space"],
16: [f"S: a total solar eclipse over a wide green valley near {TOWN}, the dark disk of the Moon covering the Sun with a glowing ring around it, no people"],
17: ["D: d_eclipse | the Sun, the Moon in the middle and the Earth in a line, a cone of shadow from the Moon onto the Earth, then the Moon crossed out",
     f"C: byte_nova | {BN} on {HILL} in daylight, both looking up at a plain bright Sun through dark eclipse glasses, Nova shrugging, Byte disappointed"],
18: [f"S: {BEACH} at night under stars, small gentle waves, no people"],
# chapter 2
19: ["D: d_bulge | the Earth with the oceans stretched into an oval bulge pointing at the Moon",
     f"C: nova | {NOVA} standing on {BEACH} pointing at the sea and explaining, a sunny morning"],
20: ["D: d_tide_bars | two bars: 'Moon' tall, 'Sun' less than half as tall"],
21: [f"S: {BEACH} at high tide on a normal day, waves reaching the rocks, no people",
     f"S: {BEACH} on a day with a tiny tide, the waterline barely moved, tide pools half dry, no people",
     f"C: byte_nova | {BN} standing on {BEACH} looking at a half-dry tide pool, Byte scratching his head, Nova with her hands on her hips"],
22: ["S: a tide pool between rocks with a small red crab, starfish, snails and seaweed, sunlight on the water, no people"],
23: ["S: a wave washing into a rocky tide pool full of starfish, mussels and seaweed, splashing foam, no people",
     "S: the same small red crab in its tide pool waiting in still, warm, half-empty water, no people"],
24: ["S: wide muddy flats at low tide with wading birds pecking for food, shallow channels, the seaside town far away, no people",
     "E: same scene and camera, the mudflats mostly covered by water, the birds standing in the shallows"],
25: ["S: a sandy beach at dusk with several horseshoe crabs crawling out of the shallow waves onto the sand, seaweed, no people",
     "S: a close-up of horseshoe crabs digging in wet sand near the waterline at dusk, small waves behind, no people"],
26: ["S: a sandy beach with small shorebirds pecking at tiny green eggs in the sand near the waterline, calm sea, no people"],
27: [f"S: {TOWN} harbour with a big cargo ship waiting outside the harbour wall at low water, no people",
     f"S: a stickman surfer {F} in a green wetsuit carrying a surfboard on {BEACH}, looking at the small waves"],
28: ["S: an ancient prehistoric shoreline with a strange old fish with stubby fins crawling from a tide pool onto mossy rocks, giant ferns behind, no people",
     "E: same scene and camera, the fish a little further up the rocks, the tide pool behind it"],
29: [f"C: byte_nova | {BN} sitting on the rocks of {BEACH} at sunset, looking out at the calm sea, thoughtful faces",
     "S: a coral reef under the sea at night, dark blue water, soft corals and sleeping fish, no people"],
# chapter 3
30: ["S: a colourful coral reef at night in dark blue water, many corals of different shapes, gentle moonlight from above, no people"],
31: ["S: a coral reef at night releasing clouds of tiny pink and white eggs floating up through the water like snow, no people",
     "E: same scene and camera, even more eggs filling the water like a snowstorm"],
32: ["S: a coral reef at night with only a few scattered eggs drifting, dark water, no moonlight, no people"],
33: ["S: a close-up of a shiny dung beetle on dry savanna ground rolling a big round ball, grass and pebbles around, night, no people"],
34: ["S: a dung beetle rolling its ball in a straight line across sandy ground at night under a bright moon, its track behind it, no people",
     "S: a dung beetle standing on top of its ball and looking up at a bright moon, savanna night, no people"],
35: ["S: a dung beetle under a starry sky with the Milky Way glowing faintly, rolling its ball slowly, no moon, no people",
     "S: a dung beetle on sandy ground at night with a messy looping circular track behind it, a cloudy dark sky with no moon, no people"],
36: ["S: an African savanna at dusk, a lion crouching in tall golden grass, acacia trees in the distance, no people"],
37: ["D: d_lions | a moon-phase strip with a lion icon: few attacks before full moon, two to four times more after it",
     "S: a small village of round huts on the savanna at night, warm firelight, tall grass all around, no people"],
38: ["S: a lion with glowing eyes in tall grass on a very dark starry night, the village of huts far away, no people"],
39: ["S: tiny baby sea turtles crawling down a sandy beach toward the sea at night, the water shimmering in moonlight, no people",
     "E: same scene and camera, the first turtles reaching the waves"],
40: [f"S: tiny baby sea turtles on a dark beach crawling away from the sea toward the warm glow of {TOWN}, no people"],
41: [f"B: {BYTE} at the round table in {KITCHEN}, flipping through the big paper wall calendar with blank pages, curious face",
     "D: d_month | the word MOON turning into MONTH, with a crescent moon"],
42: ["D: d_calendar | four festival icons around a moon: a crescent with a lantern, a red lantern, a decorated egg, an oil lamp"],
43: [f"C: trio | {TRIO} sitting around the round table in {KITCHEN} with the big blank calendar spread out, all three scratching their heads"],
44: ["S: a wide view of the Earth from space at night with city lights and no Moon anywhere, stars, no people"],
# chapter 4
45: ["D: d_tilt | the Earth on a tilted axis line, angle marked 23.4 degrees, a small Sun to the side"],
46: ["D: d_seasons | the Earth at two sides of the Sun: summer on one side with the north leaning in, winter on the other",
     f"S: {FARM} in summer with golden fields and green trees, then the same farm in winter covered in snow, split down the middle, no people"],
47: [f"B: {BYTE} kneeling on the floor of {BED}, gently touching a spinning wooden top to keep it upright, focused face"],
48: ["D: d_precess | the Earth with a slightly fat middle, its axis tracing a slow circle like a spinning top, small arrows from Jupiter and Venus bouncing off"],
49: ["D: d_rock | a small arc showing the axis rocking gently between 22.1 and 24.5 degrees, '41,000 years'"],
50: ["S: the red planet Mars from space with polar ice caps and two tiny lumpy moons far away, stars, no people",
     f"C: nova | {NOVA} in {OBS} looking at Mars through the giant telescope, serious face"],
51: [f"C: nova | {NOVA} arguing with a stickman professor {F} in a brown tweed jacket and a bow tie beside a big globe in {OBS}"],
52: ["D: d_models | two dials: an old model with a huge wide swing, a newer model with a smaller swing, both bigger than today",
     "S: the Earth from space tilted far over on its side with sunlight on one pole, stars, no Moon, no people"],
53: [f"S: {FARM} in a scorching summer, cracked dry fields and a huge sun, no people",
     f"S: {FARM} buried in deep snow in a long freezing winter blizzard, no people",
     f"C: gramps | {GRAMPS} shovelling deep snow by the red barn of {FARM}, wearing a thick scarf over his brown cardigan, tired face"],
54: ["S: a spinning Earth in space with faint blue tidal bulges in the oceans, stars behind, no Moon, no people"],
55: ["S: a prehistoric jungle with a long-necked dinosaur eating from tall trees at sunset, a volcano far away, giant ferns, no people",
     "E: same scene and camera, the sun sinking fast below the horizon"],
56: ["D: d_clock | a 24-hour clock face with a padlock on it"],
57: [f"B: {BYTE} lying on the grass of {HILL} at night looking up at the starry sky, thoughtful face",
     "S: the early Earth from space, glowing hot with volcanoes and lava oceans, stars, no people"],
# chapter 5
58: ["S: two planets colliding in space, a huge bright flash and a spray of glowing rock, stars, no people"],
59: ["S: a glowing ring of rocky debris circling the young hot Earth in space, stars, no people",
     "E: same scene and camera, the debris slowly clumping into a small new moon"],
60: ["S: a peaceful Earth from space with a crescent Moon beside it, oceans and clouds, stars, no people",
     f"S: {BEACH} at sunset under a rising full Moon, the tide coming in over the rocks, no people"],
61: [f"S: {TOWN} on a moonless night, very dark blue, a few stars reflected in the harbour, no people",
     f"C: trio | {TRIO} standing together on {HILL} on a dark moonless night, looking up at the empty sky, uneasy faces"],
62: ["S: the Earth and the Moon in space with a dotted arrow showing the Moon drifting a little further out, stars, no people"],
63: [f"C: nova | {NOVA} at her desk in {OBS} holding a small ruler next to her fingernails, a curious smile",
     "D: d_fingernail | a fingernail and a ruler: '3.8 cm a year'"],
64: ["D: d_drift | the Moon on a long slow conveyor arrow, a snail beside it for scale"],
# outro
65: [f"B: {BYTE} stepping out of the back door of his house into a garden at night, looking up, a wooden fence, a tree and flowers, the bright full Moon above",
     f"C: gramps | {GRAMPS} leaning on the gate of {FARM} at night, looking up at a bright full Moon, a peaceful smile"],
66: [f"S: a bright full Moon rising over {TOWN}, silver light on the sea and rooftops, no people",
     f"C: nova | {NOVA} looking up from the doorway of the observatory at the bright full Moon, happy face"],
67: [f"C: trio | {TRIO} sitting on the wooden bench on {HILL} at night next to the telescope, Byte waving at the viewer, the full Moon above, the town lights below"],
}

# owner 2026-12-12: no extra characters unless the script demands them
OVERRIDES = {
7: [f"B: {BYTE} on {HILL} at dusk next to the telescope, waving at the viewer, the town below"],
8: [f"B: {BYTE} stepping out of the door of a little cottage beside {FARM} at night with no Moon, squinting into the dark, starlight only",
    f"S: {FARM} at night with no Moon, the path almost invisible, one lit window, no people"],
10: [f"B: {BYTE} walking down the dirt path of {FARM} on a bright moonlit night, easy to see, calm face",
     f"B: {BYTE} on the same dirt path of {FARM} on a pitch-dark night with no Moon, holding up an old lantern, the lantern is the only light, worried face"],
17: ["D: d_eclipse | the Sun, the Moon in the middle and the Earth in a line, a cone of shadow from the Moon onto the Earth, then the Moon crossed out",
     f"B: {BYTE} on {HILL} in daylight looking up at a plain bright Sun through dark eclipse glasses, disappointed face"],
19: ["D: d_bulge | the Earth with the oceans stretched into an oval bulge pointing at the Moon",
     f"S: {BEACH} on a sunny morning with the tide coming in over the rocks, no people"],
21: [f"S: {BEACH} at high tide on a normal day, waves reaching the rocks, no people",
     f"S: {BEACH} on a day with a tiny tide, the waterline barely moved, tide pools half dry, no people",
     f"B: {BYTE} standing on {BEACH} looking at a half-dry tide pool, scratching his head"],
29: [f"B: {BYTE} sitting on the rocks of {BEACH} at sunset, looking out at the calm sea, thoughtful face",
     "S: a coral reef under the sea at night, dark blue water, soft corals and sleeping fish, no people"],
43: [f"S: three stickmen {F} at a kitchen table with a big blank calendar, one in a red jacket, one in a green wrap, one in a grey cardigan, all scratching their heads, a cosy kitchen with plants"],
50: ["S: the red planet Mars from space with polar ice caps and two tiny lumpy moons far away, stars, no people",
     "E: same scene, the camera a little closer to Mars"],
53: [f"S: {FARM} in a scorching summer, cracked dry fields and a huge sun, no people",
     f"S: {FARM} buried in deep snow in a long freezing winter blizzard, no people"],
61: [f"S: {TOWN} on a moonless night, very dark blue, a few stars reflected in the harbour, no people",
     f"B: {BYTE} standing alone on {HILL} on a dark moonless night, looking up at the empty sky, uneasy face"],
63: [f"B: {BYTE} at the desk in {BED} holding a small ruler next to his fingernails, a curious smile",
     "D: d_fingernail | a fingernail and a ruler: '3.8 cm a year'"],
65: [f"B: {BYTE} stepping out of the back door of his house into a garden at night, looking up, a wooden fence, a tree and flowers, the bright full Moon above"],
66: [f"S: a bright full Moon rising over {TOWN}, silver light on the sea and rooftops, no people",
     "E: same scene and camera, the Moon a little higher, its light brighter on the sea"],
67: [f"B: {BYTE} sitting on the wooden bench on {HILL} at night next to the telescope, waving at the viewer, the full Moon above, the town lights below"],
}
SHOTS.update(OVERRIDES)
