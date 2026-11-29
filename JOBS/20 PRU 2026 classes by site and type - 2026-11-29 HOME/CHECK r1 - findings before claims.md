# CHECK r1 - findings before claims (blind checker, 2026-11-29)

Written before reading the builder's program, TIE.txt or CSV. My scripts: `C:\Users\Sergio\AppData\Local\Temp\claude\73e885b30a82884a\8529ccc7-de38-495d-9cc2-81374b73bf78\scratchpad\checker\c1.py` to `c6.py`. Only columns Class Code, Course Code, First Date, Site, Status were read from `Sergio 2026`, by header name.

## STEP 1 - my own count

**Source facts (Sergio 2026, header row 3):** 4,705 student rows, 552 class codes. No class code is split across two courses, sites or first dates (0 splits). First dates run 2026-01-10 to 2026-12-27.

**Codes outside the maps:** course `RESCH` at site `CPSWB`: one class, R261227-ACPS1, first date 2026-12-27, 53 rows. It is not in the summary's course list and is after 12/20; I leave it out. `VABEACH3` does not occur; `VABEACH` (2 BRCE classes) and `VABEACH2` (63 classes) both map to Virginia Beach. No other code outside the maps.

**Summary (f32ce509-Class_Data.xlsx, 2027 Projections, rows 95-105, col H):** 3WBRE 45, 3WBRM 9, ARC 1, BRC2P 1, BRC2W 14, BRCE 345, BRCEM 44, BRCES 1, BRCR 6, BRCSA 2, IME 28 = 496. By type: 2-Wheel 398, 3-Wheel 54, ARC 1, BRC2 15, IME 28.

**Rules tried (classes per course code minus summary):**
- Every class code, any date (551): BRCE +33, BRCEM +9, IME +7, ARC +2, 3WBRE/3WBRM/BRC2W/BRCES +1. Far off.
- Class with at least one graded student (status I-PASS, I-FAIL*, I-DROPX, I-RETAKE, COMPLETE), any date to 12/20 (505): BRCE +6, BRCEM +1, 3WBRE +1, 3WBRM +1. Those 9 extra are the 11/21 weekend classes.
- **Best: graded class AND First Date on or before 2026-11-20 (497): BRCE +1, every other code exact.** Any cut from 11/14 to 11/20 gives the same 497; a cut of 11/13 or earlier gives BRCE -3, 3WBRE -2, BRC2W -1; 11/21 or later gives 505.

**Is the cut grounded or tuned?** Partly grounded: the same file's note "Classes For Each Site ... as of 11/20/26" (2027 Projections A72:D82) dates the summary's snapshot, and the summary cannot have counted classes whose results were entered after it was run. But the cut is also the one that fits, so it is fitted to the summary, not read from it. Student totals do not tie exactly under any cut (e.g. BRCE passed: summary 2,564, export to 11/20 2,592; BRCES passed 5 vs 8), so the summary is a different, earlier snapshot of the same system. The note's site counts (total 448, Manassas Mall 81, Woodbridge 71, no Clarksburg) match neither my graded counts nor all-class counts; I did not use them.

**The gap:** 2-Wheel 399 vs 398, BRCE +1. I cannot name which class from the files. Weakest candidate: B260328-29ANEW1 (Newport News, 3/28, one I-PASS, two N-CANCEL), not proven.

**My site x type count (graded, First Date <= 2026-11-20):**

| Site | 2-Wheel | 3-Wheel | ARC | BRC2 | IME | Total |
|---|---|---|---|---|---|---|
| Clarksburg | 44 | 9 | 0 | 0 | 0 | 53 |
| Colonial Heights | 34 | 8 | 0 | 1 | 2 | 45 |
| Fairfax GMU | 31 | 0 | 0 | 0 | 0 | 31 |
| Manassas GMU | 39 | 0 | 0 | 0 | 0 | 39 |
| Manassas Mall | 57 | 8 | 1 | 8 | 7 | 81 |
| Newport News | 75 | 6 | 0 | 0 | 7 | 88 |
| Stafford | 22 | 7 | 0 | 0 | 0 | 29 |
| Virginia Beach | 47 | 9 | 0 | 0 | 3 | 59 |
| Woodbridge | 50 | 7 | 0 | 6 | 9 | 72 |
| **Total** | **399** | **54** | **1** | **15** | **28** | **497** |

For reference, every class code (any date): 2-Wheel 441, 3-Wheel 56, ARC 3, BRC2 16, IME 35 = 551.

## STEP 2 - against the builder's files (read only after STEP 1 above)

Read: `build_classes_by_site_type.py`, `TIE.txt`, `PRU 2026 classes by site and type - for Rick.csv`. Nothing of the builder's was re-run or overwritten; my compare is `c7.py` in my scratchpad folder.

- **Rule:** the builder's rule is the same as mine: one class = one Class Code, counted if First Date <= 2026-11-20 and at least one student has a status starting I- or COMPLETE.
- **The 45 rows:** 45 rows, 45 unique site x type pairs, every count equal to mine (0 mismatches), total 497. In every row the course_codes split adds up to the count.
- **Per type vs summary:** 2-Wheel 399/398, 3-Wheel 54/54, ARC 1/1, BRC2 15/15, IME 28/28; per code only BRCE differs, 346/345. TIE.txt names that gap (+1, BRCE) as I found it.
- **Personal columns:** the program finds the five columns by header name and uses only those. openpyxl hands it whole rows in memory, but it writes and prints no other column. It also asserts that no class code is split. OK.
- **Correction to my STEP 1:** I gave the summary rows as 95-105. The right rows are 94-104 (3WBRE row 94 to IME row 104), as TIE.txt cites them. The counts were right.
- **Minor, not a count fault:**
  (a) TIE.txt puts the one RESCH/CPSWB class (12/27) under "after 11/20/26" and so shows "unknown code/site []". The out-of-map code is therefore not named. It does not change any row.
  (b) TIE.txt names the gap only as "BRCE +1". It does not say which class or why, and neither can I from these files.
  (c) The 11/20 cut is grounded by the note "as of 11/20/26", but the 11/14 to 11/20 window is also the one that fits. The program's comment "summary pasted 2026-11-20" is a claim I did not verify.
  (d) Student totals in the summary do not tie to the export under any cut. The summary is an earlier snapshot.

RESULT: PASS
