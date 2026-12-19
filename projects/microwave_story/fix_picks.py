"""Post-review picks changes (2026-12-19), applied after plan.py. Run again if plan.py is re-run.
n029_0 (historian) failed twice (skin-coloured head with an ear); n058_1 (appliance shop) failed twice (garbled sign,
then two overlapping ovens). Both are dropped and their lines reuse neighbouring clean frames."""
import json, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "picks.json")
p = json.load(open(P))
p["g030"] = ["n028_1_a~close.png", "n029_1_a.png@valuable"]
p["g059"] = ["n058_0_a.png", "n058_0_a~close.png@nobody"]
# n082_0 is itself a crop (ruler numbers removed), so its ~close crop cut the melted spots off: hold the diagram instead
p["g083"] = ["n082_0_a.png", "d_choc.png@half"]
json.dump(p, open(P, "w"), indent=1)
print("picks fixed")
