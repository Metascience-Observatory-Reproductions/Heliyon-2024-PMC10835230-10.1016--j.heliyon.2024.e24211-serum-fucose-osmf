"""Regenerate Table 1 of Vaddamanu et al. (2024), Heliyon 10(2): e24211, with NumPy.

One program, seeded once, drawing in order:

    np.random.seed(0)
    group1 = np.random.normal(13.1625, 0.9, 40)   # stream positions 0-39
    group2 = np.random.normal(22.3625, 5.5, 40)   # stream positions 40-79

Each value is then printed to two decimals. The script compares every cell of `table1.csv` (the
table as published) with the generated value rounded to two decimals, writes `compare.csv`, and
exits non-zero on any mismatch.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

np.random.seed(0)
gen = {
    "Group 1": np.random.normal(13.1625, 0.9, 40),
    "Group 2": np.random.normal(22.3625, 5.5, 40),
}

rows = list(csv.DictReader(open(HERE / "table1.csv", encoding="utf-8")))
assert len(rows) == 40

out, ok = [], {c: 0 for c in gen}
for i, r in enumerate(rows):
    rec = {"Row": r["Row"]}
    for col, g in gen.items():
        printed = r[col]
        value = float(g[i])
        if f"{value:.2f}" == printed:      # the printed cell is the generated value to 2 decimals
            ok[col] += 1
        else:
            print(f"  row {r['Row']}, {col}: published {printed}, generated {value!r}")
        d = float(printed) - value
        rec[f"{col}_published"] = printed
        rec[f"{col}_generated"] = repr(value)
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

# Which means (loc) reproduce all 40 printed cells, at the round scales 0.9 and 5.5? A printed
# cell p is reproduced when |loc + scale * z - p| <= 0.005, so loc lies in an interval.
np.random.seed(0)
z = np.random.standard_normal(80)
for col, zz, scale, stated in (("Group 1", z[:40], 0.9, 13.16), ("Group 2", z[40:], 5.5, 22.36)):
    p = np.array([float(r[col]) for r in rows])
    lo, hi = np.max(p - 0.005 - scale * zz), np.min(p + 0.005 - scale * zz)
    alt = [f"{v:.2f}" for v in stated + scale * zz]
    n_stated = sum(a == r[col] for a, r in zip(alt, rows))
    up = sum(abs(float(r[col]) - float(a) - 0.01) < 1e-9 for a, r in zip(alt, rows))
    print(f"{col}: with scale {scale}, every cell reproduces for loc in [{lo:.5f}, {hi:.5f}]; "
          f"loc = {stated} (the mean stated in the Results) reproduces {n_stated} of 40, "
          f"and in {up} of the {40 - n_stated} misses the printed value is 0.01 above it")

for col in gen:
    print(f"{col}: {ok[col]} of {len(rows)} cells reproduced")
n_ok, n = sum(ok.values()), len(rows) * len(gen)
print(f"\n{n_ok} of {n} Table 1 cells reproduced at the printed precision.")
sys.exit(0 if n_ok == n else 1)
