# PRU for Rick, 2026-11-29: 2026 classes only

The first part of the format in C:\AI_Building\AI_Financials\04 Budget\2027\04 PowerRide University\PRU FOR RICK - the format.md. It holds only `year` 2026, `measure` classes. Other measures, 2027 and `PRU figures by month.csv` come with job 21: the planner will hold and export them itself.

## Source
- `H:\Shared drives\PRU ANALYSIS\2027 Planner data\Sergio PRU Class Data.xlsx`, md5 73f114c28065272c8588767ce1b85312, sheet `Sergio 2026` (one row per student booking; only Class Code, Course Code, First Date, Site and Status are read).
- One class = one Class Code. A class counts if its First Date is on or before 2026-11-20 and at least one student has a course result (status I-* or COMPLETE). Month = the First Date's month.
- Program: `..\build_classes_by_site_type.py`; tie detail: `..\TIE.txt`.

## Tie 1: classes against the course summary
Summary: Class_Data.xlsx, sheet 2027 Projections, "Course Summary Report for Dates :01/01/26 - 12/20/26", G94:H104.
| class_type | this file | summary |
|---|---|---|
| 2-Wheel (BRCE, BRCEM, BRCES, BRCR, BRCSA) | 399 | 398 |
| 3-Wheel (3WBRE, 3WBRM) | 54 | 54 |
| ARC | 1 | 1 |
| BRC2 (BRC2P, BRC2W) | 15 | 15 |
| IME | 28 | 28 |
| First Ride | 0 | no code in the summary |
| All | 497 | 496 |

**Gap: 2-Wheel +1, from BRCE (346 against 345).** Which class it is, and at which site, is not known from the files. Nothing was dropped to force the tie. The summary's student totals do not tie to this export either, so the summary was likely run on an earlier copy of the data.

Every class is placed at a site, so none goes under `All`. One class is outside the maps and left out: R261227-ACPS1, course RESCH, site CPSWB, 2026-12-27.

## Ties 2 and 3
Not in this file (no revenue or cost_of_sale rows).

## Tie 4
class_type only 2-Wheel, 3-Wheel, ARC, BRC2, IME; site only the nine listed in the format. Zero rows left out.
