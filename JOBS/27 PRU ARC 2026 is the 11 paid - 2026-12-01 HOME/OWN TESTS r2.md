# Job 27 - own tests, round 2 (builder's own; not a verdict)

Page: `C:\AI_Building\AI_PRU\JOBS\27 PRU ARC 2026 is the 11 paid - 2026-12-01 HOME\job27 e1b7e31e.html` (md5 e1b7e31e88acf48d271f2f43b808183a, 224,665 bytes), built by `build_j27b.py` (same folder) from job26 cf1473d3.html.
It repairs blind check r1 (`CHECKER FINDINGS r1.md`, FAIL) on his question 5 "Yes, 10 (Recommended)" and question 6 "No, keep 2".
Run: http://localhost:8827, built-in browser, fresh load, nothing typed. Clock at copy: 2026-12-01 23:18:47.

| Test | Result |
|---|---|
| 1. 2026 ARC | PASS: CARRIED[0] n Apr 6, Dec 4 = 10; cls26 Apr 1, Dec 1 = 2. The ARC and Other "Classes" row shows Dec 1, year 2. The class-date data shows Manassas Mall ARC c Apr 1, Dec 1 and Woodbridge ARC 0 |
| 2. 2027B ARC | PASS: April 6 students, $1,194, coach $390; December 4, $796, $390; year 10 students, $1,990, coach $780, GP $1,210 |
| 3. Diff vs cf1473d3 | PASS: 101 cells, only in Summary, ARC and Other, and 2027 Goals. 2027B sales $1,715,583.50 -> $1,716,625.36; COGS $592,797.34 -> $593,187.34; GP $1,122,786.16 -> $1,123,438.02; 2026 students 4,360 -> 4,365; 2026 classes 523 -> 524; 2027B classes 543 -> 544; students 4,564 -> 4,569; LDW and parts $77,166.06 -> $77,212.93 |
| 4. Whole students | PASS: no decimal on any "Students" row; SELFTEST worst 3.93e-10, same as job 26 |
| 5. Sources note | PASS: names the class code, and now names the Manual Log for ARC's 2026 classes and students (r1 slip 3) |

r1 slip 4: the December class now sits at Manassas Mall, in the detail rows and in both fill blocks.
Failed checks on job 27 so far: 1 counted from a checker (r1). My TEST1 own-test fault was fixed before r1.
