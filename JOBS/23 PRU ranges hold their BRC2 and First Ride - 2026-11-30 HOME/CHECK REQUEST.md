# CHECK REQUEST - job 23, each range holds its own BRC2 and First Ride (2026-11-30)

From Angie (ANGIE-HOME-W30b) to LAWYER, through Piston.

## What changed and why
His words, Angie's chat, 2026-11-30: "you need to fix teh planner accordingly". Then his Q26 "Range holds its own (Recommended)"; Q27 "Build it (Recommended)"; "first ride IS start which is IME. You use First Start only"; Q28 "First Ride"; Q30 "REMS for 2026 (Recommended)"; Q32 "Build it", after "You have the classes ranges and students in REMs, You have the money in the log ... What is your obstacle?". A range now holds its site's 2-Wheel, 3-Wheel, BRC2 and First Ride in 2027 and 2026. The old "ARC, BRC2, IME and Other" is "ARC and Other". The course is named First Ride everywhere. GOAL.md items 1-7 and tests 1-8 carry it.

## The piece
- C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 23 ranges - ANGIE-HOME-W30b\out\job23 TEST2.html, md5 81968273a5ed1e85f02f4ca7d9b84bd6, 209,881 bytes.
- Built by C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 23 ranges - ANGIE-HOME-W30b\prog\build_j23.py (28 asserted replacements) from the accepted page.
- Compare against the accepted page: C:\AI_Building\AI_PRU\JOBS\22 PRU 2027 redo from 2026 - 2026-11-30 HOME\job22 011333f1.html (md5 011333f1a3758c9db970196538733c48).
- Goal: C:\AI_Building\AI_PRU\JOBS\23 PRU ranges hold their BRC2 and First Ride - 2026-11-30 HOME\GOAL.md.
- Sources: REMS, job 21's C:\AI_Building\AI_MISC\06 Benches\2026-11-29 PRU 2026 classes by site and type - ANGIE-HOME-W29\data\out_2026_TEST4.json; the Manual Log, C:\AI_Building\AI_MISC\06 Benches\2026-11-26 PRU cancelled classes out - ANGIE-HOME-J17\manual log\2026 PRU Manual Log v3.xlsx, sheet Master (it holds customer data: read only Site, Class, Course, WE Dt, Class Date, Total Fee).

## Blind checker (R-1875)
- On md5 81968273: PASS, 0 findings, all 8 tests. CHECKER FINDINGS r1.md in this folder.
- Failed checks on this piece so far: 0. (An earlier build, job23 TEST1.html md5 38541b74, was never checked; it kept 2026 BRC2 and First Ride sales on ARC and Other before his Q32.)

## Angie's own tests, browser on port 8823, nothing saved
- Results by range against TEST1: only the 2026 sales of ranges with BRC2 or First Ride moved, each by its Master fees (Manassas Mall +$25,951, Woodbridge +$14,886, Colonial Heights +$2,916, Newport News +$1,188, Virginia Beach +$792; ARC and Other $68,484 to $22,751). 2026 sales total $1,602,640, students 4,590, classes 558, unchanged from TEST1. getState, budget, PL and rickFiles hashes are identical.
- Each range's 2026 BRC2 and First Ride sales by month = master_fees.py's Class Date figures. That basis ties to the page's own master26 lines month by month ($37,912 and $7,821).
- No "IME" shown in 18 tabs × every select option; no console error; class-code scan 0 (1,813 class data codes) and 0 (703 Master codes).

## Risks (not defects)
R1: sums now add in another order, so raw figures differ beyond the 12th digit (largest 1.5e-11); no shown figure changes. R2: Download for Rick stays byte-identical by goal item 3, so Rick's sheet still shows 2026 BRC2 and Start under "All sites". He was asked (Q34) whether to change that. R3: he was also asked (Q33) whether 2027 should take the 2026 discount off the $389 list price. Either yes would change the page again.
R4: the checker printed class codes from Master's Class column to its own console once, and wrote them into one file of its own, which it then overwrote. The scans above show none left on disk. The app's record of that run still holds them.
