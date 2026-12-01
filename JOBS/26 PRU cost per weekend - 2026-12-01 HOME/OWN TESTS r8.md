# Job 26 - Angie's own tests, r8, on job26 2476a0eb.html (2026-12-01)

Not a verdict (R-0012). Piece: job26 2476a0eb.html, md5 2476a0eb1b5b701575891b5bd77a06a5, 224,166 bytes. It was built by build_j26.py from job25 dec4131e.html, with the same book and class data as r6 and r7. GOAL.md md5 is b8c05589b1695cdf40412ec4a6114963.

**Why there is a round 8.** Round 7 (b5841f11) fixed checker r6's two faults (his Q84), and its checker was stopped before any verdict when his Q86 changed the cost. He asked why cost of goods sold falls while 20 more classes run, then answered Q86 "Extra classes add coaches". Each extra class now adds its range's 2026 coach cost per class. Round 8 carries both the r7 fix and Q86.

## Why cost of goods sold fell in r7 (his question)
- 2026: 586,516.45. 2027 in r7: 579,476.45. The difference, −7,040.00, sits all in ARC and Other: 7,430 → 390.
  - HD is out in 2027 (his words 150/151, job 09). Its 2026 coach cost of 6,850 goes.
  - ARC's coach cost goes from 580 to 390 (1 class).
- Every range's coaches and rent were the same in both years, because the weekends are the same (268) and cost followed weekends (Q59). So the 21 extra classes added 0.

## Tests, r8 (storage cleared before and after)
| Test | Result |
|---|---|
| 13. Extra-class cost | 2027 coaches are 427,898.11, which is 413,965.32 + 13,932.79. The extras: Clarksburg 2-Wheel 9 × 612.00 = 5,508.00; Virginia Beach 2-Wheel 9 × 597.17 = 5,374.50; Fairfax GMU 2-Wheel 1 × 1,192.97; Woodbridge 2-Wheel 1 × 928.66; Woodbridge First Ride 1 × 928.66. Total 13,932.79. Each per-class cost is the range's 2026 coach cost ÷ its 2026 classes. PASS |
| 13. Typed | One more class above 2026 in Stafford 2-Wheel (Aug): Stafford coaches +1,048.28 (= 31,448.40 ÷ 30), rent +0, total coaches +1,048.28. PASS |
| Download for Rick | Cost of sale lines add to 427,898.12, and rent is 165,511.13. Revenue adds to 1,638,417.44, unchanged. Students are 4,564, all whole. PASS |
| 4. Margin | Cost of goods sold 593,409.24; gross profit 1,715,583.50 − 593,409.24 = 1,122,174.26, 65.4%. That is above 2026's 64.7%. PASS |
| 5. 2026 | diff_extra.py, TEST8 against TEST9: no 2026 key changed; the totals add. PASS |
| r7 fixes | Carried in unchanged (the build's Q84 swaps still apply). Not re-run by hand in r8. |
| 7. Console, codes | No console error; code scan finds 0 codes. PASS |
