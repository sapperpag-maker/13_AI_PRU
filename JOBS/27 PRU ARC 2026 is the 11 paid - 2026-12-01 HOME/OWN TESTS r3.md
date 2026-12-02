# Job 27 - own tests, round 3 (builder's own; not a verdict)

Page: `C:\AI_Building\AI_PRU\JOBS\27 PRU ARC 2026 is the 11 paid - 2026-12-01 HOME\job27 a4d11e4f.html` (md5 a4d11e4f4edccb5c7e8e5170fef583be, 224,878 bytes), built by `build_j27c.py` (same folder) from job26 cf1473d3.html.
It repairs blind check r2 (`CHECKER FINDINGS r2.md`, FAIL) on his question 7: "Yes, fix and recheck (Recommended)".
Run: http://localhost:8827, built-in browser, fresh load. Clock at copy: 2026-12-01 23:40:53.

| Test | Result |
|---|---|
| r2 finding 1: the Prices tab's 2026 class count | PASS: on screen, "565 held or booked in 2026 (Manual Log)". classes2026 December 30, sum 565 |
| r2 finding 2: the REMS sentence | PASS: Rick's download, sheet 2027 Goals, row 4, and the on-screen note both read "(REMS, cancelled classes out; ARC from the Manual Log Master sheet, paid and not refunded)" (2 places in the page) |
| r2 slip S1: the ARC class rule | PASS: the note adds "(the December 27 ARC, at two sites, counts as one class at Manassas Mall, as Sergio ruled)" |
| Diff vs cf1473d3 | PASS: 102 cells, only in Summary, ARC and Other, and 2027 Goals: r2's 101 plus the download's sentence |
| 2026 ARC / 2027B ARC | PASS: 10 students, 2 classes; 2027B as in r2 |
| Whole students; SELFTEST | PASS: 0 decimals on "Students" rows; worst 3.93e-10 |

Failed checks on job 27 so far: 2 counted from a checker (r1, r2). He was asked at the second (his Q7) before this round.
