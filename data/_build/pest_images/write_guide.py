# -*- coding: utf-8 -*-
import csv, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide_irac import IRAC_ROWS
try:
    from guide_frac import FRAC_ROWS
except ImportError:
    FRAC_ROWS = []

COLS = ["moa_system", "group_code", "subgroup", "group_name", "target_site", "effect_on_pest",
        "speed_of_action", "resistance_risk", "cross_resistance_groups", "rotation_guidance",
        "max_applications_or_limits", "source_ids", "verification_status", "notes"]
out = sys.argv[1]
rows = IRAC_ROWS + FRAC_ROWS
keys = set()
for r in rows:
    k = (r["moa_system"], r["group_code"])
    assert k not in keys, k
    keys.add(k)
    assert set(r) == set(COLS), set(r) ^ set(COLS)
with open(out, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    w.writerows(rows)
print(len(IRAC_ROWS), "IRAC rows,", len(FRAC_ROWS), "FRAC rows")
