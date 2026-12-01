# Job 26 - blind checker r6 on job26 b0caacea.html (2026-12-01)

Checker: a fresh blind Opus agent launched by Angie. Its full record is on its bench: C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 blind check r6 - ANGIE-HOME-W30b-C26R6\PROGRESS.md (md5 0B9F76AF8EA40116FFC4C4C935906EDB). Piece md5 b0caacea9f1c3fdc8f0840e2912255de; GOAL.md md5 98D8DC43897AFE1EEDC7DAF3C12671BB.

**Verdict: FAIL, 2 findings.** Both show only after a figure is typed. On a fresh load, goal tests 1 to 12 pass. This is the third failed check on job 26 (r1, r3, r6), so under R-1916 it goes to Sergio before another round.

## Findings
1. **Item 12: typed students outside the 25 units stay part-students.**
   - ARC: 4.5 students per class typed in Apr gives 4.5 students, and the Download for Rick file carries 4.5.
   - Dirt Bike: 5.5 per class in Jan gives 5.5 students.
   - Cause: `carriedPlan` (n = classes × students per class) and `dirtCalc` are not rounded; only `unitPlan` uses the whole-number split.
2. **Item 10: a typed half class can place a whole extra class above its month's surplus.**
   - A class box takes one decimal.
   - Stafford 2-Wheel, Aug typed 3 and Oct typed 0.5: 1.5 classes above 2026, but 2 extras placed (Jul 1, Oct 1). Oct shows 5 students from half a class.
   - Cause: the extras count is rounded (`Math.round`), and the split rounds the 0.5 month up.

## What passed (fresh load)
- Students 4,564, all whole; each unit's months add to its year; sales = whole students × price less discount in every month.
- The 21 extra classes, whole, each within its month's surplus.
- Sales 1,715,583.50 = class fees 1,638,417.44 + Loss Damage Waiver and other parts 77,166.06 (4.7098%).
- Cost of goods sold 579,476.45; gross profit 1,136,107.05 (66.2%) against 2026's 1,074,054.57 (64.7%).
- 2026 lines equal the book; Salaries row 33 equals the book for both years.
- Tests 2, 3 and 6 pass; console clean; class codes 0.

## Risks it named
- R1: Bad Debts follows Rick's 2027 share, not the 2026 share.
- R2: Newport News, Jan 2026: 2 weekends against 1 class.
- R3: Virginia Beach's second site code, 1 weekend in May, not proved to fall on the same Saturday.
