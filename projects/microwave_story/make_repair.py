"""Repair batch for the microwave images that failed the full-size review (2026-12-19). Writes qshots_repair.json."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
shots = {s["id"]: s for p in (1, 2) for s in json.load(open(f"{D}/qshots_part{p}.json"))}
PERCY = shots["n037_0"]["prompt"].split(" frozen")[0]
KID = shots["n012_1"]["prompt"].split(" looking")[0]
LAB = "in a 1940s electronics lab with wooden workbenches, glowing vacuum tubes, copper parts, coiled cables, round dials and gauges with no writing, and tall factory windows"
KITCHEN = shots["n073_0"]["prompt"].split("surprised face, ")[1]
FIX = {
 "n001_1": ("Byte (the only stickman in an orange cap and teal hoodie) holding a melted candy bar in a plain red wrapper away from himself at arm's length "
            f"in one hand, brown goo dripping onto the floor, grossed-out face with a clean mouth, his other hand empty, {LAB}",
            "chocolate on face, eating, food in mouth, second candy bar, lollipop"),
 "n009_1": ("a stickman aunt with dot eyes and a small mouth with a hair bun, a long dark green dress and a white apron, and a stickman uncle with dot eyes "
            "and a small mouth in blue overalls and a straw hat, holding a tiny stickman baby with a plain round white head, dot eyes and a small mouth, "
            "wrapped in a white blanket, on the porch of a small wooden farmhouse in snowy 1890s Maine with pine trees and a smoking chimney",
            "realistic baby, human baby face, pink skin, ears"),
 "n012_1": (f"{KID} standing alone outside a small schoolhouse, peeking in through its window from the side, wistful face, the window glass is dark",
            "reflection, two boys, twin, mirror image"),
 "n018_0": ("a small 1920s brick workshop building near Boston with plain brick walls and no sign at all, trees and a gravel path, no people",
            "text, numbers, sign, lettering, date, plaque"),
 "n023_1": ("a thin metal submarine periscope tube with a small angled head sticking up out of a dark calm sea at night, a small white wake behind it, "
            "the submarine hidden underwater, no people", "diving helmet, dome, porthole, robot, face, lamp"),
 "n029_0": ("a stickman historian with a plain round white head, dot eyes and a small mouth, no ears and no nose, tufts of white hair, round spectacles "
            "and a tweed jacket, writing in a big book at a desk piled with old books, lamp light, the pages show only wavy lines",
            "ears, skin colour, peach skin, human face"),
 "n037_0": (f"{PERCY} frozen next to a big humming magnetron test machine with glowing orange vacuum tubes, copper pipes and round dials with no writing, "
            f"facing the camera with a surprised face, one hand touching his coat pocket, {LAB}", "extra lens, broken glasses, three lenses"),
 "n042_0": (f"{PERCY} laughing as fluffy popcorn flies all around him in a 1940s electronics lab with wooden workbenches, glowing vacuum tubes, copper parts, "
            "coiled cables and round dials, bare brick walls with no posters and no signs, tall factory windows", "text, letters, sign, poster, writing, label"),
 "n055_0": ("the back of a giant steel 1940s microwave oven as tall as a refrigerator standing in a factory workshop, copper water pipes and a rubber hose "
            "running from a tap on the wall into the oven, a puff of steam, plain steel panels with no writing, no people",
            "desert, landscape, outdoors, eyes, face, second oven, small microwave"),
 "n058_1": ("inside a dusty 1955 appliance shop, a big microwave oven on display on a wooden counter, cobwebs, shelves with toasters and radios, "
            "blank walls, no people", "text, letters, numbers, sign, poster, price tag"),
 "n073_0": ("Byte (the only stickman in an orange cap and teal hoodie) holding a dry white plate by its rim with both hands, a bowl of steaming soup "
            f"sitting on the plate, surprised happy face, {KITCHEN}", "finger in soup, spoon"),
 "n082_0": ("a flat chocolate bar on a white plate on a kitchen counter with a neat row of evenly spaced melted spots, a plain wooden ruler with only tick "
            "marks and no numbers lying beside it, a modern kitchen in the background, no people", "numbers, digits, text, desert, landscape, outdoors"),
 "n087_0": ("a glowing purple-white plasma fireball crackling like a tiny lightning bolt between two halves of a green grape on a plate inside a dark "
            "microwave oven, no people", "purple grapes, red grapes, fire, flames, plums"),
}
out = [dict(shots[i], prompt=p, neg_add=n) for i, (p, n) in FIX.items()]
json.dump(out, open(f"{D}/qshots_repair.json", "w"), indent=1)
print(len(out), "repair shots")
