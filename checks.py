"""Consistency checks for Vaddamanu et al. (2024), Heliyon 10(2): e24211. No generator needed.

Recomputes the paper's summaries (Results text, Tables 2-5) from Table 1, using the printed
values (`table1.csv`) and the unrounded generated values (the `generated` columns of
`compare.csv`, written by `replay.py`). Run `python replay.py` first.
"""

import csv
from math import sqrt
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table1.csv", encoding="utf-8")))
cmp_ = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
printed = {c: np.array([float(r[c]) for r in rows]) for c in ("Group 1", "Group 2")}
unrounded = {c: np.array([float(r[f"{c}_generated"]) for r in cmp_]) for c in ("Group 1", "Group 2")}


def anova(a, b):
    allv = np.r_[a, b]
    ssb = len(a) * (a.mean() - allv.mean()) ** 2 + len(b) * (b.mean() - allv.mean()) ** 2
    ssw = ((a - a.mean()) ** 2).sum() + ((b - b.mean()) ** 2).sum()
    return ssb, ssw, ssb / (ssw / (len(allv) - 2))


def tukey(a, b):
    """Tukey HSD for two groups: mean difference b - a and its 95% interval."""
    df = len(a) + len(b) - 2
    msw = anova(a, b)[1] / df
    q = stats.studentized_range.ppf(0.95, 2, df)
    half = q / sqrt(2) * sqrt(msw * (1 / len(a) + 1 / len(b)))
    d = b.mean() - a.mean()
    return d, d - half, d + half


print("1. Table 1 summaries vs the Results text ('13.16 and 22.36 ... 1.871 ... 4.214')")
for c in printed:
    p, u = printed[c], unrounded[c]
    print(f"   {c}: printed mean {p.mean():.4f}, SD {p.std(ddof=1):.4f}, sum {p.sum():.2f}; "
          f"unrounded mean {u.mean():.4f}, SD {u.std(ddof=1):.4f}")
print("   generator means (loc) 13.1625 and 22.3625; scales 0.9 and 5.5")

print("\n2. Table 2 (N, sum x, mean, sum x^2, SD, SE) is internally consistent")
t2 = {"Group 1": (40, 526.7, 13.1675, 7071.85, 1.871, 0.2958),
      "Group 2": (40, 894.7, 22.3675, 20704.77, 4.214, 0.6663),
      "Total": (80, 1421.4, 17.7675, 27776.62, None, None)}
for g, (n, sx, mean, sxx, sd, se) in t2.items():
    sd_calc = sqrt((sxx - sx ** 2 / n) / (n - 1))
    line = f"   {g}: sum/N = {sx / n:.4f} (printed {mean}); SD from sums = {sd_calc:.4f}"
    if sd:
        line += f" (printed {sd}); SD/sqrt(N) = {sd / sqrt(n):.4f} (printed {se})"
    print(line)
print(f"   Table 2 means minus the generator means: {13.1675 - 13.1625:.4f} and {22.3675 - 22.3625:.4f}")
print(f"   Table 1 sums are {printed['Group 1'].sum():.2f} and {printed['Group 2'].sum():.2f}, "
      f"not 526.7 and 894.7")

print("\n3. Table 3 (one-way ANOVA)")
ssb = 40 * (13.1675 - 17.7675) ** 2 * 2
ssw = (7071.85 - 526.7 ** 2 / 40) + (20704.77 - 894.7 ** 2 / 40)
print(f"   from Table 2: SS between {ssb:.4f} (printed 1692.8), SS within {ssw:.4f} (printed 829.0955), "
      f"MS within {ssw / 78:.4f} (printed 10.6294)")
print(f"   printed SS/MS give F = 1692.8 / 10.6294 = {1692.8 / 10.6294:.4f} (caption: 159.2564)")
for lab, d in (("printed", printed), ("unrounded", unrounded)):
    b, w, f = anova(d["Group 1"], d["Group 2"])
    fs = stats.f_oneway(d["Group 1"], d["Group 2"])
    print(f"   Table 1 {lab}: SS between {b:.4f}, SS within {w:.4f}, F = {f:.4f}, p = {fs.pvalue:.3g} "
          f"(F-Stat column: 88.45, P-Value <0.0001)")

print("\n4. Table 4 (Tukey HSD: mean difference 6.8638, lower 5.4108, upper 8.3167)")
for lab, d in (("printed", printed), ("unrounded", unrounded)):
    md, lo, hi = tukey(d["Group 1"], d["Group 2"])
    print(f"   Table 1 {lab}: mean difference {md:.4f}, lower {lo:.4f}, upper {hi:.4f}")

print("\n5. Table 5 (chi-square 0.494, p 0.781)")
for df in (1, 2, 3):
    print(f"   chi-square 0.494 on {df} df gives p = {stats.chi2.sf(0.494, df):.4f}")
sex = [[24, 16], [30, 10]]
print(f"   sex by group (24/16 vs 30/10, Discussion): chi-square {stats.chi2_contingency(sex, correction=False)[0]:.3f}, "
      f"with Yates correction {stats.chi2_contingency(sex)[0]:.3f}")
g = np.r_[[1] * 40, [2] * 40]
for lab, d in (("printed", printed), ("unrounded", unrounded)):
    v = np.r_[d["Group 1"], d["Group 2"]]
    res = []
    # three equal-width ranges and three equal-count ranges of the pooled values
    for name, edges in (("equal-width", np.linspace(v.min(), v.max(), 4)),
                        ("tertiles", np.quantile(v, [0, 1 / 3, 2 / 3, 1]))):
        cat = np.clip(np.searchsorted(edges, v, side="right") - 1, 0, 2)
        ct = np.array([[np.sum((g == k) & (cat == j)) for j in range(3)] for k in (1, 2)])
        ct = ct[:, ct.sum(0) > 0]
        res.append(f"{name} {stats.chi2_contingency(ct)[0]:.2f}")
    print(f"   Table 1 {lab} values, group by three value ranges: chi-square " + ", ".join(res))

print("\n6. Direction of the difference")
print(f"   Group 2 mean minus Group 1 mean (printed): {printed['Group 2'].mean() - printed['Group 1'].mean():.4f}; "
      f"{np.sum(printed['Group 2'] > printed['Group 1'].max())} of 40 Group 2 values exceed the Group 1 maximum "
      f"({printed['Group 1'].max():.2f})")

print("\n7. Disclosure words in the article (needs the Europe PMC XML in sources/; skipped otherwise)")
xml = sorted((HERE / "sources").glob("*.xml")) if (HERE / "sources").is_dir() else []
if xml:
    import re
    text = re.sub(r"<[^>]+>", " ", xml[0].read_text(encoding="utf-8"))
    for w in ("simulat", "synthetic", "seed", "hypothetic", "illustrat", "random"):
        hits = [text[max(0, m.start() - 60):m.start() + 40].replace("\n", " ") for m in re.finditer(w, text, re.I)]
        print(f"   {w}: {len(hits)} occurrence(s)" + "".join(f"\n      ...{h}..." for h in hits))
else:
    print("   sources/ has no XML; skipped")
