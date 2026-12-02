# Job 27 - own tests, round 1 (builder's own; not a verdict)

Page: `C:\AI_Building\AI_PRU\JOBS\27 PRU ARC 2026 is the 11 paid - 2026-12-01 HOME\job27 c683d876.html` (md5 c683d87697e06884a95bfdf55f5a7bfa, 224,546 bytes).
Built by `build_j27.py` (same folder) from `C:\AI_Building\AI_PRU\JOBS\26 PRU cost per weekend - 2026-12-01 HOME\job26 cf1473d3.html` (md5 cf1473d3...), 8 exact swaps, each found once.
Run: served at http://localhost:8827, built-in browser, fresh load, nothing typed. Clock at copy: 2026-12-01 22:33:17.

| Goal test | Result |
|---|---|
| 1. 2026 ARC 11 students, 2 classes | PASS: CARRIED[0] n = 11, cls26 = 2, s26 = 11; 2026 classes total 523 -> 524, students 4,360 -> 4,366 |
| 2. 2027B ARC | PASS: classes Apr 1, Dec 1; students Apr 7, Dec 4 = 11; sales $2,189 (11 x $199, the page's Prices tab rate); coaches Apr 2 ($580), Dec 1 ($390) = $970 |
| 3. Diff of every figure, every sheet, vs cf1473d3 | PASS: 107 cells change, only in sheets Summary, ARC and Other, 2027 Goals. No other range moves. 2027B sales $1,715,583.50 -> $1,716,833.74; COGS $592,797.34 -> $593,377.34; GP $1,122,786.16 -> $1,123,456.40; margin 65.45% -> 65.44%; 2027B students 4,564 -> 4,570, classes 543 -> 544 |
| 4. Whole students; job 26 tests | PASS: every "Students" row is whole; the only decimals are "Students per class" averages (allowed). SELFTEST worst 3.9e-10, as job 26 |
| 5. Sources note names the class code | PASS: rendered text "sheet Sergio 2026, class code (to count classes), course, first date, site and status" |

## Notes for the checker

- **LDW and other parts rise $56.23.** They follow class fees under job 26's rule item 9, so the ARC fee rise carries through to them. This is part of "the totals they feed".
- **ARC "Students per class" row: 4 -> 5.5 for months with no class.** This is the coach-rule base: 11 students ÷ 2 classes. April shows 7 because it is typed.
- **Goal item 2 says "each class at its rate".** The page prices ARC at $199 a student, the Prices tab rate; whether that equals Class Data's 2027 Projections rate for ARC was not checked here. That is $2,189 for 11.
- **One fault found and fixed in TEST1.** The ARC note read "8 students in 2 classes", taken from class data fill (Woodbridge December s = 1). s26 was set to the Manual Log's 11, which made TEST2.
