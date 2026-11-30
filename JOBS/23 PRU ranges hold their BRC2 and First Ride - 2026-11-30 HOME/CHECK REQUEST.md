# CHECK REQUEST - job 23, each range holds its own BRC2 and First Ride (2026-11-30)

From Angie (ANGIE-HOME-W30b) to LAWYER, through Piston. This replaces the earlier draft for TEST2, which was never sent.

## What changed and why
Sergio's words, in Angie's chat, 2026-11-30:
- "you need to fix teh planner accordingly"; Q26 "Range holds its own (Recommended)"; Q27 "Build it (Recommended)".
- "first ride IS start which is IME. You use First Start only"; Q28 "First Ride".
- Q30 "REMS for 2026 (Recommended)".
- Q32 "Build it", after "You have the classes ranges and students in REMs, You have the money in the log ... What is your obstacle?".
- "didn we say 20 class? 10 beach 10 clarcksburg", "do 20 total more for 2027"; Q36 "Total 543 (Recommended)".
- "keep discounts"; Q37 "Yes, take them off (Recommended)"; Q38 "Inside sales (Recommended)".
- "34 yes"; Q39 "Put it in (Recommended)".

What the page now does:
- A range holds its site's 2-Wheel, 3-Wheel, BRC2 and First Ride, in 2027 and in 2026. "ARC and Other" holds the rest.
- The course is named First Ride everywhere.
- 2027 = 2026 + 20 classes, 543 in all.
- 2027 2-Wheel and 3-Wheel fees are less the 2026 discount per student, kept inside sales.
- Download for Rick's detail file adds 2026 BRC2 and First Ride sales by site, as measure revenue_manual_log.

These are GOAL.md items 1 to 10, with tests 1 to 11.

## The piece
- C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 23 ranges - ANGIE-HOME-W30b\out\job23 TEST4.html, md5 9ebfda007569248e223a6164ff53a5f3, 210,684 bytes.
- How it was built, from the accepted page, by three programs in C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 23 ranges - ANGIE-HOME-W30b\prog\:
  1. build_j23.py makes TEST2;
  2. plan_543.py makes TEST3;
  3. build_j23b.py makes TEST4.
  Each program asserts its replacements.
- Compare against the accepted page: C:\AI_Building\AI_PRU\JOBS\22 PRU 2027 redo from 2026 - 2026-11-30 HOME\job22 011333f1.html (md5 011333f1a3758c9db970196538733c48).
- Goal: C:\AI_Building\AI_PRU\JOBS\23 PRU ranges hold their BRC2 and First Ride - 2026-11-30 HOME\GOAL.md.
- Sources:
  - REMS, job 21: C:\AI_Building\AI_MISC\06 Benches\2026-11-29 PRU 2026 classes by site and type - ANGIE-HOME-W29\data\out_2026_TEST4.json.
  - The Manual Log: C:\AI_Building\AI_MISC\06 Benches\2026-11-26 PRU cancelled classes out - ANGIE-HOME-J17\manual log\2026 PRU Manual Log v3.xlsx, sheet Master. It holds customer data, so read only Site, Course, WE Dt, Class Date, Total Fee and Disc $. Never read or print the Class column; it holds class codes.
- The page is served at http://localhost:8823/ (folder out\).

## Blind checker (R-1875)
- On md5 9ebfda007569248e223a6164ff53a5f3: PASS, 0 findings, all 11 tests. Its report is CHECKER FINDINGS r2.md in this folder.
- Failed checks on this piece so far: 0. Earlier, TEST2 (md5 81968273) passed checker r1 on tests 1-8.

## Angie's own tests, browser on port 8823, nothing saved
- 2027 sales $1,673,081.35. The byMonth file ties to it. 2027 classes 543. Discount off: $92,820.97.
- The revenue_manual_log totals equal Master's 2026 Total Fee: BRC2 $37,912; IME $7,821.
- SELFTEST worst 7.3e-12. No console error.
- Total Fee is after Disc $. Fee + discount lands on a list price, for example 236 BRCE rows at $333 + $36 = $369 (fee_net_check.py).

## Risks (not defects)
- R1. Sums now add in another order, so raw figures differ beyond the 12th digit. No shown figure changes.
- R2. The page has no charset line, so "÷" and "×" in notes show garbled. This was there before this job.
- R3. The Discounts card's table still lists Military and VIP claims only ($22,601 for 2027) beside "$92,821 off". That is wording only.
- R4. Checker r1 printed class codes from Master to its own console. They were never on disk, but the app's record of that run holds them.
- R5. Both of checker r2's rules answers were longer than the tool's output limit, and the app saved them itself in the session's tool-results folder. The checker says it saved nothing and read both whole, in parts. The checker's first md5 call also piped its output, against the launch.
