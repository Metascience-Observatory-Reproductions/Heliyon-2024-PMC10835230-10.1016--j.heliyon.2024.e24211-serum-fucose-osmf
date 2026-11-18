# Reproducing data in "Up regulation of serum L fucose glycoprotein as a diagnostic biomarker for dysplasia in oral sub mucous fibrosis patients" with a random number generator

## Summary

- All **80 cells of Table 1** are reproduced: the serum L-fucose values of 40 patients in each
  group.
- The recipe is NumPy's legacy generator with seed 0: `normal(13.1625, 0.9, 40)` for Group 1,
  then `normal(22.3625, 5.5, 40)` for Group 2, each value printed to two decimals.
- The paper presents these values as serum L-fucose levels measured by ELISA in 80 patients
  with oral submucous fibrosis. No simulation is mentioned anywhere in the article.
- The F statistic in Table 3 (88.45) and all three numbers of the Tukey test in Table 4 (6.8638,
  5.4108, 8.3167) equal those computed from the **unrounded** generated values; the printed
  Table 1 values give 88.50, 6.8655, 5.4126 and 8.3184.
- The group means stated in the Results (13.16 and 22.36) are the generator's means to two
  decimals, not the means of Table 1 (13.44 and 20.31).

## Paper

Vaddamanu S. K., Saini R. S., Veerabasavaiah B. T., Alhamoudi F. H., Alshadidi A. A. F.,
Lo Giudice A., Cicciù M., Minervini G. "Up regulation of serum L fucose glycoprotein as a
diagnostic biomarker for dysplasia in oral sub mucous fibrosis patients." *Heliyon* 2024;
10(2): e24211. [doi:10.1016/j.heliyon.2024.e24211](https://doi.org/10.1016/j.heliyon.2024.e24211) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC10835230).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

**Table 1**, captioned "Values of both groups.", has two columns, "Group 1" and "Group 2", of
40 values each, printed to two decimals. `table1.csv` is the table as published, transcribed
from the Europe PMC XML (the row number is added; the table has no patient identifier).

What the paper says about these values:

- Methodology: the groups are "Group I -40 OSMF with dysplasia (case)" and "Group II - 40 OSMF
  without dysplasia (control)".
- Methodology: "5 ml of blood was drawn from the study subjects." and "The samples were then
  used for the analysis of serum L Fucose levels using ELISA."
- Statistical analysis: the data "entered into Microsoft Excel", then analysed with "SPSS
  (Statistical Package for Social Sciences, version 17.0)".
- Results: "Group I comprised 40 OSMF patients with dysplasia (cases), while Group II consisted
  of 40 OSMF patients without dysplasia (controls) (Table 1)."
- Results: "The average serum L-fucose levels for Group I and Group II were 13.16 and 22.36,
  respectively, with standard deviations of 1.871 for Group I and 4.214 for Group II (Table 2)."
- Data availability statement: "Data are available upon request to the corresponding author."

The words simulated, synthetic, seed, hypothetical and illustrative do not occur in the article;
"random" occurs only in the title of a cited reference (`checks.py` item 7, which reads the
article XML from `sources/` when it is present).

## Finding

The whole table is reproduced by one short program:

```python
import numpy as np
np.random.seed(0)
group1 = np.random.normal(13.1625, 0.9, 40)   # Table 1, "Group 1"
group2 = np.random.normal(22.3625, 5.5, 40)   # Table 1, "Group 2"
# each value printed to two decimals, in draw order
```

- **Group 1: 40 of 40 cells.** Normal draws with mean 13.1625 and SD 0.9, stream positions
  0–39.
- **Group 2: 40 of 40 cells.** Normal draws with mean 22.3625 and SD 5.5, stream positions
  40–79, directly after Group 1.
- Row *k* is draw *k* − 1 of its column: the table lists the values in draw order.
- **The means.** With SDs 0.9 and 5.5, every cell reproduces for a mean in [13.16222, 13.16258]
  (Group 1) and [22.36212, 22.36254] (Group 2). 13.1625 and 22.3625 are the only multiples of
  0.0005 in them, 0.0025 above the means stated in the Results (13.16 and 22.36), which
  reproduce 36 and 31 of 40 cells (see "Not explained").
- The article does not say that any of these values were simulated.

Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv`, exits
non-zero on any mismatch, and ends with:

    80 of 80 Table 1 cells reproduced at the printed precision.

## Published vs generated values

Generated values are rounded to two decimals, as printed. `compare.csv` has the exact generated
values and the differences.

<table>
<tr><th rowspan="2">Row</th><th colspan="2">Canal Curvature (°)</th><th colspan="2">Volumetric Canal Size (mm³)</th><th colspan="2">Root Roundness Index</th><th rowspan="2">Fusion Status (Binary)<br>published / generated</th><th rowspan="2">Bifurcation Present<br>published / generated</th><th rowspan="2">Morphotype<br>published / generated</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>28.49014</td><td>28.49014</td><td>28.66412</td><td>28.66412</td><td>0.659539</td><td>0.659539</td><td>1 / 1</td><td>1 / 1</td><td>Simple / Simple</td></tr>
<tr><td>2</td><td>26.58521</td><td>26.58521</td><td>24.43556</td><td>24.43556</td><td>0.636855</td><td>0.636855</td><td>0 / 0</td><td>0 / 0</td><td>Complex / Complex</td></tr>
<tr><td>3</td><td>28.94307</td><td>28.94307</td><td>25.16882</td><td>25.16882</td><td>0.625374</td><td>0.625374</td><td>1 / 1</td><td>1 / 1</td><td>Complex / Complex</td></tr>
<tr><td>4</td><td>31.56909</td><td>31.56909</td><td>21.43813</td><td>21.43813</td><td>0.617956</td><td>0.617956</td><td>0 / 0</td><td>0 / 0</td><td>Complex / Complex</td></tr>
<tr><td>5</td><td>26.29754</td><td>26.29754</td><td>23.63904</td><td>23.63904</td><td>0.570859</td><td>0.570859</td><td>0 / 0</td><td>0 / 0</td><td>Complex / Complex</td></tr>
<tr><td>…</td><td colspan="9">rows 6–15 in <code>compare.csv</code></td></tr>
<tr><td>16</td><td>25.31314</td><td>25.31314</td><td>21.94789</td><td>21.94789</td><td>0.667251</td><td>0.667251</td><td>0 / 0</td><td>0 / 0</td><td>Complex / Complex</td></tr>
<tr><td>17</td><td>23.96151</td><td>23.96151</td><td>25.52216</td><td>25.52216</td><td>0.596431</td><td>0.596431</td><td>0 / 0</td><td>0 / 0</td><td>Complex / Complex</td></tr>
<tr><td>18</td><td>27.94274</td><td>27.94274</td><td>20.10082</td><td>20.10082</td><td>0.617632</td><td>0.617632</td><td>0 / 0</td><td>0 / 0</td><td>Complex / Complex</td></tr>
<tr><td>19</td><td>24.27593</td><td>24.27593</td><td>21.67953</td><td>21.67953</td><td>0.643251</td><td>0.643251</td><td>1 / 1</td><td>0 / 0</td><td>Complex / Complex</td></tr>
<tr><td>20</td><td>22.76309</td><td>22.76309</td><td>25.49215</td><td>25.49215</td><td>0.669022</td><td>0.669022</td><td>0 / 0</td><td>0 / 0</td><td>Simple / Simple</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The stated means are the generator's means, not the table's.** Table 1 has means 13.4423
   and 20.3078 and SDs 0.9709 and 4.5125. The Results report means 13.16 and 22.36 (the
   generator means 13.1625 and 22.3625 to two decimals) and SDs 1.871 and 4.214.
2. **Table 2 describes a different set of numbers.** It is internally consistent: Σx/N gives
   its means 13.1675, 22.3675 and 17.7675, and Σx² gives its SDs 1.871 and 4.214. But Table 1
   sums to 537.69 and 812.31, not 526.7 and 894.7. Table 2's two means are each 0.0050 above the
   generator means.
3. **Table 3 mixes two sources.** Its sums of squares (1692.8 between, 829.0955 within) and
   mean square (10.6294) follow from Table 2, and 1692.8 / 10.6294 = 159.2564 is the F-ratio
   in the caption. The F-Stat column prints 88.45. A one-way ANOVA on the unrounded generated
   values gives F = 88.4524; on the printed Table 1 values, F = 88.4955.
4. **Table 4 was computed from the unrounded generated values.** Its mean difference, lower
   bound and upper bound are 6.8638, 5.4108 and 8.3167. A Tukey HSD on the unrounded values
   gives exactly these to four decimals; on the printed values it gives 6.8655, 5.4126 and
   8.3184.
5. **Table 5 is not reproduced.** Its p-value (0.781) is the upper tail of a chi-square of 0.494
   on 2 degrees of freedom (0.7811), so three categories were compared. Grouping the pooled
   Table 1 values into three equal-width ranges or into tertiles gives chi-square 40.75 or
   42.83. The sex split in the Discussion (24/16 vs 30/10) gives 2.051, or 1.425 with Yates'
   correction.
6. **Group labels.** In Table 1, Group 2 is higher (35 of its 40 values exceed the Group 1
   maximum of 15.21). The Methods call Group I the dysplasia group; the Results report "a
   significantly elevated serum L-fucose level in Group I"; the Abstract says "Group II patients
   (those with OSMF and dysplasia) exhibited markedly elevated mean serum L-fucose levels".

## Not explained

- **The 0.0025 offset.** Means of 13.16 and 22.36 miss 4 and 9 cells, each printed one
  hundredth above the generated value. The same shift in both columns may come from an
  unidentified step between drawing and printing rather than from means of 13.1625 and
  22.3625; a shift common to both groups leaves the F and Tukey numbers unchanged.
- **Table 2.** Its sums, means and SDs do not follow from Table 1, and the 80 values they
  summarise are not published.
- **Table 5.** The categorisation behind the chi-square test is not described, and the tested
  variants do not give 0.494.
- **Other patient data.** Age, sex and habits are reported only as counts or percentages and
  could not be compared with the stream.

## Open checks

- The paper names Excel and SPSS 17.0. Table 4's columns (group 1, group 2, mean difference,
  adjusted p, lower, upper, "Reject Null Hypothesis" = "True") follow the order of the
  `pairwise_tukeyhsd` summary in Python's statsmodels, and its p of 0.001 may be that package's
  floor in older versions. Neither was checked against SPSS or a statsmodels version.
- One web search found no earlier version (thesis, preprint, abstract); institutional
  repositories were not searched.

## Technical notes

- NumPy's legacy `normal(loc, scale, n)` is `loc + scale * standard_normal(n)` from the polar
  Box–Muller method, which produces normals in pairs. Both calls take an even number (40), so
  the second call starts at stream position 40 with no cached value. The screen labels this
  stream `numpy_legacy:normal:even`, seed 0.
- The kit below uses the screen's fitted maps (`13.1616 + 0.9004 * z`, `22.3623 + 5.5003 * z`).
  For Group 2 row 1 its map gives 16.5949 (16.59); the kit reads "16.60" as 16.6 with tolerance
  0.05. The recipe above gives 16.59546, which prints as 16.60.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## Related reproductions

- Related flagged paper (no reproduction repo yet): Alshadidi A. A. F., Aldosari L. I. N.,
  Alshehri A. H. A., Binduhayym R. I. H., Kondaveeti R., Gurumurthy V., Vaddamanu S. K. *The
  efficacy of freehand, pilot drilled and fully guided implant surgery in partially edentulous
  patients: A randomized control trial.* PLOS One 2026; 21(1), doi:10.1371/journal.pone.0341894;
  shared authors Sunil Kumar Vaddamanu and AbdulKhaliq Ali F. Alshadidi (College of Applied
  Medical Sciences, King Khalid University, in both papers). The screen matched several columns
  of its supplementary dataset to NumPy's legacy normal stream with seed 42.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 1, column 'Group 1' | `np.random.seed(0)`, then `np.random.normal(13.1616, 0.9004, 40)` | — | 0–39 | 40 of 40 |
| F1B2 | Table 1, column 'Group 2' | `np.random.seed(0)`, then `np.random.normal(22.3623, 5.5003, 80)` | — | 40–79 | 40 of 40 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table1.csv` | Table 1 as published (row, Group 1, Group 2), from the Europe PMC XML |
| `replay.py` | regenerates Table 1 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | recomputes the Results means and SDs and Tables 2–5 from Table 1, printed and unrounded; searches the article XML for disclosure words |
| `compare.csv` | per row and group: published value, generated value (exact), diff (published − generated) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The authors extend their appreciation to the Deanship of Scientific Research at King Khalid University for funding this work through Small group Research Project under grant number RGP1/347/44."
