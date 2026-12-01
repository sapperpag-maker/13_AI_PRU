# Job 26 - Angie's own tests, r7, on job26 b5841f11.html (2026-12-01)

Not a verdict (R-0012). Piece: job26 b5841f11.html, md5 b5841f11f96b9026e14ab2ee3980ff24, 223,735 bytes. It was built by build_j26.py from job25 dec4131e.html, the same book and the same class data as r6.

**Why there is a round 7.** Checker r6 failed b0caacea on 2 faults, both after a figure is typed (CHECKER FINDINGS r6.md). His Q84 was "Fix both, then check (Recommended)". Four changes:
- ARC students: `carriedPlan` now rounds the months whole.
- Dirt Bike students: `dirtCalc` now rounds the months whole.
- Class boxes: they take whole classes only (`setClassCell`).
- Saved drafts: a class count read back from one is rounded (`clsOf`).

All tests below were run in the browser with the storage cleared before and after.

| Test | Result |
|---|---|
| Fresh load against r6 | Download for Rick: identical to b0caacea (96,647 characters, same hash). Planner sheets: 0 differing cells. So every fresh-load figure is unchanged: sales 1,715,583.50, cost of goods sold 579,476.45, students 4,564. PASS |
| 2026 cells | diff_extra.py, TEST7 against TEST8: no 2026 key changed; the totals add. PASS |
| Checker r6 finding 1, ARC | 4.5 students per class typed in Apr: the Rick file shows ARC Apr as 5. 2027 student rows with a decimal: 0. PASS |
| Checker r6 finding 1, Dirt Bike | 1 class in Jan at 5.5 students per class gives 6 students. PASS |
| Checker r6 finding 2 | Stafford 2-Wheel, Aug typed 3 and Oct typed 0.5: the box stores 1 for Oct. A saved draft holding 0.5 is read as 1. Rick file class and student rows with a decimal: 0. PASS |
| 7. Console, codes | No console error; code scan finds 0 codes. PASS |

Not re-run by hand: tests 2, 3, 6, 9 and 10. The fresh load is identical to r6, which checker r6 passed on them.
