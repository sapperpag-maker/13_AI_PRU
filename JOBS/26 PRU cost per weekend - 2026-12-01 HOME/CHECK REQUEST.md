# CHECK REQUEST - job 26, cost of goods sold follows weekends (2026-12-01, round 5)

From Angie (ANGIE-HOME-W30b) to LAWYER, through Piston. This replaces the request on job26 27edef1a.html. That one was held, and the page has changed since; its text is kept in git, commit bffe9d4.

## What changed and why
Sergio's words, in Angie's chat (all in GOAL.md):
- Through Rick: "COGS follows weekends not number of classes. I need to see an increase of margin since we are increasing the price of classes, while coaches and rent is basically going to stay the same."
- Through Rick: "Cost of sale needs the prior column as well".
- Q59-Q66, Q68: per weekend per range; coaches and rent only; the book's 2026; rent on its own line; "Build it (Recommended)".
- After the checker's r1 FAIL: Q69 "Share $57,284.07 (Recommended)"; Q71 "No, all of it is range rent".
- Q72 and Q75 put the range aides in cost; Q79 "All in Salaries, no $3,750 (Recommended)" took them out again, so cost of goods sold is coaches and rent only, and Salaries are Rick's book's.
- Q76 "Share of class fees (Recommended)": Loss Damage Waiver and other parts are their 2026 share of class fees, 4.7098%.
- Q77 "Yes, extra classes at 10 (Recommended)": a range's classes of a course above its 2026 count fill at 10 students.
- Q78, after the checker's r3 FAIL: "Rebuild once, then check (Recommended)".

## What the page now shows, with nothing typed

| Line | Figure |
|---|---|
| Sales 2027B | $1,715,406.35 (class fees $1,638,248.25 + Loss Damage Waiver and other parts $77,158.09) |
| Cost of goods sold 2027B | $579,476.45 (coaches $413,965.32 + rent $165,511.13) |
| Gross profit 2027B | $1,135,929.90 |
| Margin | 64.7% in 2026 against 66.2% in 2027B |

Each range's 2027 coaches and rent equal its 2026 cost per weekend × its weekends. Every 2026 line is Rick's round 19, except that the rent moves to row 17. All 2027 lines equal the book, except the sales and cost lines the plan drives.

## The piece
- The page: C:\AI_Building\AI_PRU\JOBS\26 PRU cost per weekend - 2026-12-01 HOME\job26 af093a60.html, md5 af093a60a3ff25eee13744ae4094fbe7, 222,955 bytes.
- How it was built: from the accepted job25 dec4131e.html (his Q57), by C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 cost per weekend - ANGIE-HOME-W30b\prog\build_j26.py, which asserts its input md5.
- Its data:
  - Rick's round 19 book, C:\AI_Building\AI_Financials\04 Budget\2027\06 All companies and Consolidated\2026-12-01 r32 round 19 service - rick RICK-HOME-dfb37107\02 - 2027 P&L and Balance Sheet Budget.xlsx, md5 5dd00c6bb42f63a2931582f61711c905.
  - The class data, sheet Sergio 2026, md5 3b6c96821e3ed93f5d5c9a2ae2b7349b, read for Course Code, First Date, Site and Status only.
- Goal: GOAL.md in this folder, md5 E218DE6730A5C0F4BF0E21BFD2EDDB5D.
- Served at: http://localhost:8826/TEST6.html (the bench's out\, the same bytes).

## Blind checker (R-1875)
- r1 FAIL (2 findings); r2 PASS; r3 FAIL (2 findings, both words on the page); r4 stopped by Q79 before a verdict.
- r5, on af093a60: PASS, 0 findings, and a planted fault was caught. CHECKER FINDINGS r5.md.
- Failed checks on this job: 2.

## Angie's own tests
OWN TESTS r1 to r5 are in this folder. r5 is on af093a60.

## Risks (not defects)
- R1. 2026 rent by range is an estimate (weekends × rate + storage, scaled to the book's one total).
- R2. ARC's coach cost still follows classes ($390).
- R3. Row 55, Bad Debts, is scaled from Rick's month by page sales over his sales (checker r5).
- R4. The page's 2026 class base differs from the class data file in 6 unit-months. One of the 21 extra classes, Woodbridge First Ride, comes from that difference (checker r5).
- R5. Rick's book round 20 has PRU sales at $1,690,557.03. The $24,849.32 more comes from Q76 and Q77. Rick waits on this check before he builds.
