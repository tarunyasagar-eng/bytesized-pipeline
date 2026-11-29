"""Second half of the money video (segments 53-109) on the GPU-light plan:
D = hand-made diagram card (make_cards.py), K = Byte pose cut-out on an empty Qwen background (comp_shots.py),
R = reuse an earlier clean frame (narration calls back to it), Q = new Qwen image (p ids, fixed pipeline).
Writes qshots_half2.json (Kaggle), comps.json, and half2_picks.json (merged into picks.json after review)."""
import json
BYTE = "Byte (the only stickman in an orange cap and teal hoodie)"
F = "with dot eyes and a small mouth"
BG = {  # empty backgrounds for the Byte composites (blank ref, no people)
 "bg_museum": "a warm wooden museum hall with glass display cases of ancient coins along the walls, soft spotlights, empty floor in the foreground, no people",
 "bg_room": "a cozy modern bedroom with a desk, laptop and a window at dusk, empty floor in the foreground, no people",
 "bg_fire": "a pile of banknotes catching fire on a dark stone floor on the left side of the picture, dark background, empty space on the right, no people",
 "bg_city": "a sunny modern city street with shops, a bank and a cash machine, empty pavement in the foreground, no people",
 "bg_burger": "an empty retro burger joint interior with a red counter, menu boards with only pictures, stools, empty floor in the foreground, no people",
}
PLAN = {
 53: ("K", "bg_museum", "07_presenting_something_with_both", 0.5),
 54: ("Q", f"a stickman craftsman {F} in an ancient Lydian red tunic and headband, standing at a workbench in a sunny ancient workshop, a glowing light bulb idea above his head"),
 55: ("Q", "close-up of a hammer striking a metal stamp onto a small lump of pale gold electrum, a simple lion head shape pressed into the metal, sparks, wooden anvil, no people"),
 56: ("Q", f"a stickman king {F} in a gold crown and purple robe proudly holding up a small stamped gold lump, palace hall"),
 57: ("Q", f"{BYTE} handing a small gold coin to a stickman fruit seller {F} in a green tunic and straw hat at an ancient market stall, both smiling"),
 58: ("Q", "a few small ancient gold and silver coins glowing on a museum display stand, dark background, spotlight, no people"),
 59: ("Q", f"a stickman king {F} in a tall gold crown and red robe standing between two big piles of shiny gold coins and silver coins, treasury room"),
 60: ("Q", f"a stickman king {F} in a tall gold crown and red robe lounging happily on top of a huge mountain of gold coins, treasury room"),
 61: ("D", "d061"),
 62: ("Q", f"a stickman emperor {F} in a laurel wreath and white toga proudly holding up a giant silver coin that shows a simple drawing of his own round stickman head, palace"),
 63: ("K", "bg_museum", "15_smug_grin_with_arms", 0.3),
 64: ("Q", f"a stickman Roman emperor {F} in a laurel wreath and purple toga sneakily pouring dull grey metal into a pot of melted silver, dark mint workshop"),
 65: ("D", "d065"),
 66: ("Q", f"a stickman market seller {F} in a brown apron frowning and shaking his head at a stickman customer {F} in a blue toga holding out dull grey coins, Roman market stall"),
 67: ("K", "bg_museum", "04_pointing_straight_up", 0.68),
 68: ("Q", f"{BYTE} struggling to carry a heavy bulging sack of coins, sweating, plain warm background"),
 69: ("Q", f"a stickman merchant {F} in a blue Chinese robe and black cap pushing a wooden cart overloaded with long strings of iron coins, old Chinese street"),
 70: ("Q", f"a stickman shopkeeper {F} in a brown robe behind a counter with chests of coins handing a paper receipt to a stickman merchant {F} in a blue robe and black cap, old Chinese shop"),
 71: ("Q", "close-up of an old paper banknote with simple wave patterns and a red square seal stamp, no writing, on a wooden table, no people"),
 72: ("Q", f"a stickman traveller {F} in a medieval European green cap and brown cloak staring in amazement at a paper banknote in his hands, Chinese palace courtyard"),
 73: ("Q", f"a stickman official {F} in a red robe and black hat staring at a wooden printing press with a greedy grin, dark workshop"),
 74: ("E", 73, "same scene and camera, piles of paper banknotes now fly out of the printing press and the official throws his arms up happily"),
 75: ("D", "d075"),
 76: ("Q", "a snowy 1600s Swedish town with red wooden houses and a church, a copper mine entrance on a hill, no people"),
 77: ("Q", "a huge stack of giant square copper plates in a lantern-lit copper mine, no people"),
 78: ("Q", f"{BYTE} straining to carry a huge heavy square copper plate past a grocery stall full of vegetables"),
 79: ("Q", f"a stickman banker {F} in a black 1600s coat and white collar handing a paper banknote across a wooden bank counter to a stickman customer {F} in a brown coat and green hat"),
 80: ("D", "d080"), 81: ("D", "d081"), 82: ("D", "d082"),
 83: ("K", "bg_room", "30_holding_both_hands_out", 0.62),
 84: ("K", "bg_fire", "10_shocked_with_both_hands", 0.72),
 85: ("D", "d085"), 86: ("D", "d086"),
 87: ("K", "bg_city", "20_having_an_idea_with", 0.35),
 88: ("Q", "a neat stack of small sealed foil fish packets on a metal table, plain grey background, no people"),
 89: ("D", "d089"),
 90: ("K", "bg_city", "27_running_fast_to_the", 0.55),
 91: ("Q", f"a stickman diner {F} in a grey 1950s suit and hat handing a small plain card to a stickman waiter {F} in a white jacket and bow tie, 1950s restaurant"),
 92: ("Q", "a cash machine, a laptop showing a simple bank screen with no writing, and a smartphone being tapped on a card reader, arranged on a counter, bright modern style, no people"),
 93: ("K", "bg_room", "19_thinking_with_a_hand", 0.66),
 94: ("D", "d094"), 95: ("D", "d095"),
 96: ("R", "n049_1_a.png"),
 97: ("K", "bg_room", "06_open_palm_shrug", 0.38),
 98: ("K", "bg_city", "21_looking_up_at_the", 0.62),
 99: ("Q", f"a mysterious stickman {F} in a dark grey hoodie with the hood up typing on a laptop at night, a glowing plain gold coin floating above the laptop, dark room"),
 100: ("D", "d100"), 101: ("D", "d101"),
 102: ("R", None), 103: ("R", None),   # callbacks to the opening burger-joint frames, picked after review of m ids
 104: ("Q", f"{BYTE} at a burger joint counter looking at his smartphone and slapping his forehead"),
 105: ("Q", f"{BYTE} tapping his smartphone on a card reader that shows a big green tick, burger joint counter, smiling"),
 106: ("Q", "two smartphones side by side with a glowing number flying from one screen to the other, plain warm background, no people"),
 107: ("D", "d107"),
 108: ("K", "bg_burger", "32_thumbs_up", 0.5),
 109: ("K", "bg_burger", "31_waving_hello", 0.5),
}
shots, comps, picks = [], [], {}
for k, p in BG.items(): shots.append({"id": "p" + k, "prompt": p, "seg": 0, "ref": "blank"})
for seg, v in PLAN.items():
    g = f"g{seg+1:03d}"; kind = v[0]
    if kind == "Q":
        ref = "byte1" if v[1].startswith("Byte") else ("blank" if "no people" in v[1] else "stick1")
        shots.append({"id": f"p{seg:03d}_0", "prompt": v[1], "seg": seg, "ref": ref}); picks[g] = [f"p{seg:03d}_0_a.png"]
    elif kind == "E":
        shots.append({"id": f"p{seg:03d}_0", "prompt": v[2], "seg": seg, "from": f"p{v[1]:03d}_0"}); picks[g] = [f"p{seg:03d}_0_a.png"]
    elif kind == "D": picks[g] = [v[1] + ".png"]
    elif kind == "K":
        comps.append({"id": f"k{seg:03d}", "bg": f"p{v[1]}_a.png", "pose": v[2], "x": v[3], "h": 0.62}); picks[g] = [f"k{seg:03d}.png"]
    elif kind == "R": picks[g] = [v[1]] if v[1] else []
json.dump(shots, open("qshots_half2.json", "w"), indent=1); json.dump(comps, open("comps.json", "w"), indent=1)
json.dump(picks, open("half2_picks.json", "w"), indent=1)
n = {c: sum(1 for v in PLAN.values() if v[0] == c) for c in "QEDKR"}
print(len(shots), "Qwen images (", len(BG), "backgrounds +", n["Q"] + n["E"], "scenes );", n["D"], "cards;", n["K"], "Byte composites;", n["R"], "reused")
