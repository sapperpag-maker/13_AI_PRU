# Job 26 - blind checker r9 on job26 cf1473d3.html (2026-12-01)

Checker: a fresh blind Opus agent, ad770f4776822fa06, which did not build the page. Its record: C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 blind check r9 - ANGIE-HOME-W30b-C26R9\PROGRESS.md (md5 10c3694cd8fc4cfc477f658a3d38706e, 3,082 bytes). Piece md5 cf1473d32858640ee419ada65bf7b2b6; GOAL.md md5 5e07cc93cbc2c858324fecb2ef89ba1d. Both md5s were read off disk by Angie at 2026-12-01 10:44 EST.

It invoked office-review-adversarially and pru-figures-tie-out before checking, and read its rules answer whole.

**Verdict: PASS, 0 findings.**

Failed checks on job 26 so far: 4 (r1, r3, r6, r8).

## What it re-derived
- Book 2026 (round 19, 'PRU P&L', md5 5dd00c6bb42f63a2931582f61711c905): Cost of Sales 421,005.32; Rent 165,511.13; sales 1,660,571.02; Salaries 306,983.76.
- Spread 57,284.07 = All|All 49,390.57 + BRC2|All 7,893.50.
- 2026 weekends counted from sheet Sergio 2026 (class data md5 3b6c96821e3ed93f5d5c9a2ae2b7349b), allowed columns only: 268. All 9 ranges and every month equal the page.
- All 9 ranges: cost per class, 2027 coaches, rent per weekend and 2027 rent. Each of the 108 range-months: coaches = cost per class × classes; rent = rent per weekend × weekends. 0 faults.
- 2026: cost of goods sold 586,516.45; gross profit 1,074,054.57; 64.68%.
- 2027B: sales 1,715,583.50; cost of goods sold 592,797.34 (coaches 427,286.21 + rent 165,511.13); gross profit 1,122,786.16; 65.45%.
- Classes 523 → 543; students 4,360 → 4,564; weekends 268 → 268.
- Typed classes:
  - Stafford +2 classes: coaches +2,096.56, rent 0.
  - Newport News −3 classes: coaches −1,835.72, rent 0.
  - No other range moved.
- Typed weekends:
  - Woodbridge +1 weekend: rent +961.31, coaches 0.
  - Stafford −2 weekends: rent −964.75, coaches 0.
- 3 planted faults, each caught: coaches by weekends, rent by classes, coaches × 1.01.
- Every 2026 row equals book column AB, except the rent move (rows 17, 18, 20, 72, 78, 80, each ±165,511.13). Operating profit is equal.
- Salaries equal the book in both years.
- The LDW ratios match.
- 21 extra classes, as the goal lists, each whole.
- No student decimals.
- No console errors.
- 0 class codes (with a planted control found).
- Every note says coaches follow classes and rent follows weekends.

## Risks it named (not findings)
1. The class data's split of 2026 classes by range differs a little from the classes the page shows (Newport News 94 against 93, Woodbridge 73 against 72, Virginia Beach 63 against 64, Stafford 29 against 30).
2. A saved draft with a part weekend (35.5) loads unrounded; typing rounds.
3. The Dirt Bike card still costs coaches per weekend. Whether Q87 reaches it is Sergio's call.
4. Bad Debts follows Rick's monthly ratio, as the book does.
5. Only the total of each range's own 2026 coach cost was tied to the book.

## Not checked
- 2026 monthly book lines (the book has none).
- The per-site coach source file itself.
- The Trends tab in its 2027B view.
- How the xlsx downloads render.

## Angie's check of its hand-back
- Its 46 shell commands, read from its own transcript (agent-ad770f4776822fa06.jsonl): 0 with a delete, a redirect, or a pipe into a filter. A planted control holding both was caught, 2 of 2.
- Its mistakes: NONE. Background shells: NONE STARTED.
