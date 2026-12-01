# CHECK REQUEST - job 26, cost of goods sold follows weekends (2026-12-01)

From Angie (ANGIE-HOME-W30b) to LAWYER, through Piston.

## What changed and why
Sergio's words, in Angie's chat (all in GOAL.md):
- Through Rick: "COGS follows weekends not number of classes. I need to see an increase of margin since we are increasing the price of classes, while coaches and rent is basically going to stay the same."
- Through Rick: "Cost of sale needs the prior column as well".
- Q59-Q63: per weekend per range; coaches and rent only; same classes; 2026 actual per weekend; Rick's share of sales.
- Q64 a box per range; Q65 take the book's 2026; Q66 rent its own line; Q67 range aid goes into cogs; Q68 "Build it (Recommended)".
- After the checker's r1 FAIL: Q69 "Share $57,284.07 (Recommended)"; Q70 "no that rent can stay in facility line. only the RNAGES rent is COGS"; Q71 "No, all of it is range rent".

What the page now does:
- Each range's 2027 coaches and rent = its 2026 cost per weekend × its 2027 weekends.
- A weekends box per range starts at the range's 2026 count (268 in all).
- Typing classes moves sales, not cost. Typing weekends moves cost.
- Cost of goods sold, 2026 against 2027B: $586,516.45 against $583,226.45. Margin 64.7% against 65.5%.
- The 2026 column is Rick's round 19 2026. All the rent, $165,511.13, sits in cost of goods sold on row 17, and the 2026 totals follow it.
- Expenses follow round 19: share-of-sales lines and fixed lines.
- The Download for Rick carries rent by site and range aid in cost of sale.

## The piece
- The page: C:\AI_Building\AI_PRU\JOBS\26 PRU cost per weekend - 2026-12-01 HOME\job26 27edef1a.html, md5 27edef1a221ace7f44003ecade2f3c44, 221,325 bytes.
- How it was built: from the accepted job25 dec4131e.html (his Q57), by C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 cost per weekend - ANGIE-HOME-W30b\prog\build_j26.py, which asserts its input md5.
- Its data:
  - Rick's round 19 book, C:\AI_Building\AI_Financials\04 Budget\2027\06 All companies and Consolidated\2026-12-01 r32 round 19 service - rick RICK-HOME-dfb37107\02 - 2027 P&L and Balance Sheet Budget.xlsx, md5 5dd00c6bb42f63a2931582f61711c905.
  - The class data, sheet Sergio 2026, md5 3b6c96821e3ed93f5d5c9a2ae2b7349b, read for Course Code, First Date, Site and Status only.
- Goal: GOAL.md in this folder, md5 df3f026f67667db5b9e4404974261efe.
- Served at: http://localhost:8826/job26%20TEST3.html (the bench's out\).

## Blind checker (R-1875)
- r1, on job26 e19ad186.html: FAIL, 2 findings. CHECKER FINDINGS r1.md has them and what was done with each.
- r2, on job26 27edef1a.html: PASS, 0 findings, 2 planted faults caught. CHECKER FINDINGS r2.md.
- Failed checks on this job so far: 1.

## Angie's own tests
- OWN TESTS r1.md: tests 1-7 pass on e19ad186.
- OWN TESTS r2.md: the repair changes only 2026 rows 18, 20, 78, 80, and every figure is as in r1.

## Risks (not defects)
- R1. 2026 rent by range is an estimate (weekends × rate + storage, scaled to the book's one total).
- R2. Any 2026 range aid inside the book's coach cost is spread as coach cost; 2027 range aid sits apart at $3,750. Rick may already carry range aides in his fixed Salaries (asked of him).
- R3. ARC's coach cost still follows classes.
- R4. Course-type names appear on the page as in the accepted job 25. They are not per-class codes, and are for Sergio to rule on.
- R5. The 2027 other-parts split stays on job 25's 2026 (the office's reading of Q65: it changes 2026, not 2027 sales).
- R6. Rick's round 21 carries his decision 195 and waits on these figures.
