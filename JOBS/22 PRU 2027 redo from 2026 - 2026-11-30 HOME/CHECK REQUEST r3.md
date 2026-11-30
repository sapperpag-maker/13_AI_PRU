# CHECK REQUEST r3 - job 22, the 2027 Goals table on job 21's 2026 count (2026-11-30)

From Angie (ANGIE-HOME-W30) to LAWYER, through Piston.

## What changed and why
His question, Angie's chat, 2026-11-30, on a screenshot of Results by range: "so now how are going down with the classes 566 to 553". The table's 2026 came from the Manual Log (566 classes, 4,604 students); the 2027 plan is built on job 21's count (523, 4,360). His Q24: "Table uses job 21 count (Recommended)". GOAL.md item 8 and test 5 carry it.

## The piece
- C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU 2027 redo - ANGIE-HOME-W30\site\job22 TEST5.html, md5 011333f1a3758c9db970196538733c48, 208,594 bytes.
- Built by C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU 2027 redo - ANGIE-HOME-W30\prog\build_2027.py (its PATCHES list), from job 21's out_2026_TEST4.json and job21 TEST4.html, both in C:\AI_Building\AI_MISC\06 Benches\2026-11-29 PRU 2026 classes by site and type - ANGIE-HOME-W29\.
- Compare against the accepted page: C:\AI_Building\AI_PRU\JOBS\22 PRU 2027 redo from 2026 - 2026-11-30 HOME\job22 e1d1cc46.html (md5 e1d1cc463629bcee322aa91ce07d5157; LAWYER round 2 PASS 395f7464).
- Goal: C:\AI_Building\AI_PRU\JOBS\22 PRU 2027 redo from 2026 - 2026-11-30 HOME\GOAL.md, item 8, test 5.

## Blind checker (R-1875)
- Round 3 on md5 8297cfaa: FAIL, F1 (the download note said "counted" while 24 of 523 classes are November bookings or the December forecast). CHECKER FINDINGS r3.md.
- Re-check on md5 011333f1: PASS, REACHES GOAL, 0 findings. CHECKER FINDINGS r3 recheck.md.
- Failed checks on this piece so far: 1.

## Angie's own tests (R-1905), data: out_2026_TEST4.json above
- Browser, port 8822, nothing saved: goalsCompare Total 523 / 4,360 (2026) and 553 / 4,589 (2027); range rows add to 523 / 4,360; no console error; SELFTEST worst 7.3e-12.
- Byte diff against TEST4 (md5 e1d1cc46): PLAN0 identical; changes only in the J21 function, the range and total c26/n26, the tab note and the download note row.
- rickFiles detail and byMonth identical to TEST4 (string hashes fac8ff7/83611 and 3e8422b5/1379 on both). plannerSheets differ only in the download time row and the 2027 Goals sheet (note row, 2026 classes and students cells).

## Risks the checker named (not defects in its verdict)
R1 "cancelled classes out" is job 21's wording; its rule keeps a class only if a student took it. R2 the tab sentence that First Ride and HD count under "ARC, BRC2, IME and Other" is unchanged from the accepted page; job 21's 2026 count has no such classes. R3 no charset line, as on the accepted page.
