# CHECK REQUEST - job 24, margin % 2026 against 2027, and no weird characters (2026-11-30)

From Angie (ANGIE-HOME-W30b) to LAWYER, through Piston.

## What changed and why
Sergio's words, in Angie's chat, 2026-11-30:
- "weird characters."; "Also i need to tosee how the margin% changes."; Q41 "Results + a card (Recommended)"; Q42 "Work out 2026 by range"; Q43 "Scale to the books (Recommended)".
- "Margin should go up in 2027, we are increasing the price", "why does it stay flat?"; Q45 "Find why first (Recommended)"; Q46 "Check it against 2026 (Recommended)"; Q47 "Yes, counts only (Recommended)"; Q48 "Use 2026's mix (Recommended)".
- Q49 "Build it (Recommended)"; Q50 "Keep all five (Recommended)".
- "LDW make it 70k for 2027b"; Q51 "The whole row (Recommended)".
- Q52 "Rick's actual by site (Recommended)"; Q53 "Give HD's cost to ARC and Other".

What the page now does:
- Tells the browser its text is UTF-8, so ×, ·, ÷, – and — show as written.
- 2027 Goals: a margin card (2027B, 2026, change in points) and three columns in Results by range (Margin 2026, Margin 2027B, Change).
- 2026 gross profit by range: coach cost is each range's own 2026 cost of sale in Rick's 2026 detail; ARC and Other carries ARC's and HD's; the rest with no site and the gap to the books are spread over the nine ranges by own cost. Rent is the planner's estimate, scaled to the books. Total stays $1,058,440.
- 2027 2-Wheel coach cost follows each range's 2026 mix of one-coach and two-coach classes.
- The row "Loss Damage Waiver, other parts and range aid" has $70,000 of 2027B sales.

These are GOAL.md items 1 to 10, with tests 1 to 9.

## The piece
- C:\AI_Building\AI_PRU\JOBS\24 PRU margin and characters - 2026-11-30 HOME\job24 dd790463.html, md5 dd790463caba1e1305995e1a6309494a, 216,249 bytes (same as the bench's out\job24 TEST4.html).
- Built from the accepted page job23 9ebfda00.html (md5 9ebfda007569248e223a6164ff53a5f3) by four programs in C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 24 margin - ANGIE-HOME-W30b\prog\, each asserting its input md5 and that every replacement is found once: build_j24.py (TEST1, 72d97ad0), build_j24b.py (TEST2, 446d635e), build_j24c.py (TEST3, a88dd0c4), build_j24d.py (TEST4, dd790463).
- Goal: C:\AI_Building\AI_PRU\JOBS\24 PRU margin and characters - 2026-11-30 HOME\GOAL.md, md5 f93fb4abe8f860ff278f4ace1e289fd6.
- Sources: the page's own data (src-2026 from job 21, EXTRA); the budget workbook C:\AI_Building\AI_Financials\04 Budget\2027\rolled\02 - Consolidated SGP Budget light.xlsx, sheet PRU-pl, rows 14, 16, 72; the class data C:\AI_Building\AI_MISC\06 Benches\2026-11-29 PRU 2026 classes by site and type - ANGIE-HOME-W29\data\Sergio PRU Class Data 2026-11-30.xlsx, sheet Sergio 2026. It holds personal data: read only Class Code, Course Code, First Date, Site and Status, and the three Instructor columns for counts only; print counts only, never a code or a name.
- The page is served at http://localhost:8824/ (the bench's folder out\).

## Blind checker (R-1875)
- On md5 dd790463caba1e1305995e1a6309494a: PASS, 0 findings, points 1-7, 4 planted faults caught. Its report is CHECKER FINDINGS r2.md in this folder.
- Round 1, on TEST1 (md5 72d97ad0), PASS on tests 1-7: CHECKER FINDINGS r1.md. Failed checks on this piece so far: 0.

## Angie's own tests (R-1905)
OWN TESTS r1.md to r4.md in this folder; r4 is on this page: test_j24.py rebuilds 2026 coach and rent by block and 2027 coach by unit and month; check_j24.js compares in the browser: 0 fails; planted file: 4 fails. Data: the page's own data, the class data above (counts only, coach_mix.py), PRU-pl rows 14, 16, 72. Characters 0; class codes 0 (code_scan.py, 1,813 codes, self-test).

## Risks (not defects)
- R1. Checker r1's tie-out was FAIL: 155 planner-computed rows have no workbook cell, and 2027B sales do not tie to PRU-pl Y14. On this page 2027B sales are $1,690,557.03 against Y14 $1,728,449.94, $37,892.91 short. This is the budget book alignment Sergio ordered with Rick ("make sure you guys are aligned"); Rick gets the numbers only after LAWYER passes.
- R2. The page's sources line names "04 PRU GP rebuilt.xlsx (md5 3717f2bb), tab PRU-pl", not the workbook above; AB14, AB16 and AB72 agree. Unchanged from earlier pages.
- R3. Three ranges' margins fall in 2027B: Clarksburg -1.0, Manassas GMU -0.7, Virginia Beach -0.4 points. A figure, not a fault.
- R4. Checker r2 ran 5 piped commands, all folder or process listings, none after a program run or on the rules ask; its hand-back names one.
- R5. Angie's own rules answers (22:13) were longer than the tool's output limit and the app saved them in the session's tool-results folder; read whole there, in two parts.
