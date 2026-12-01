# Job 26 - Angie's own tests, r9, on job26 cf1473d3.html (2026-12-01)

Not a verdict (R-0012). Piece: job26 cf1473d3.html, md5 cf1473d32858640ee419ada65bf7b2b6, 224,249 bytes. GOAL.md md5 5e07cc93cbc2c858324fecb2ef89ba1d. It was built by build_j26.py with the same inputs as r6 to r8.

**Why there is a round 9.** Checker r8 failed 2476a0eb on 3 notes that still said cost follows weekends (CHECKER FINDINGS r8.md), the fourth failed check. His Q87 answer: "rent follows weekends, coaches follow classes!".
- Coaches: each range's 2026 coach cost per class × its 2027 classes, month by month. This replaces Q86's extra-only cost.
- Rent: each range's 2026 rent per weekend × its 2027 weekends, unchanged.
- The notes, range cards and download notes now say this.

All tests below were run in the browser, with the storage cleared before and after.

| Test | Result |
|---|---|
| 13. Coaches | Every range's 2027 coaches = its cost per class × its 2027 classes, for example Woodbridge 928.663323 × 74 = 68,721.09 and Newport News 611.905154 × 92 = 56,295.27. The 9 ranges add 426,896.20, plus ARC 390 = 427,286.21 (Download for Rick: 427,286.21). PASS |
| 13. Typed class | Stafford 2-Wheel +1 class in Aug: coaches +1,048.28 (= 31,448.40 ÷ 30), rent +0. PASS |
| 3. Typed weekend | Stafford 18 weekends: rent +482.38 (= 8,200.40 ÷ 17), coaches +0. PASS |
| 1. Rent | 2027 rent 165,511.13 = 2026, range by range. PASS |
| Totals | Cost of goods sold 427,286.21 + 165,511.13 = 592,797.34 (2026: 586,516.45, +6,280.89). Sales 1,715,583.50 and students 4,564, unchanged. Gross profit 1,122,786.16, 65.4% against 64.7%. PASS |
| 11. Notes | No note says "not the year's cost" or "cost per weekend x". Each range card reads, for Virginia Beach: "2026: 64 classes, 31 weekends; coaches $597 a class, rent $596 a weekend. 2027B: coaches $597 × 73 classes, rent $596 × 31 weekends." PASS |
| 5. 2026 | diff_extra.py, TEST9 against TEST10: no 2026 key changed; the totals add. PASS |
| 7. Console, codes | No console error; code scan finds 0 codes. PASS |

Risk: the Dirt Bike initiative (New initiatives tab) still has its own coach cost per weekend, from Rick's inputs. Q87 was about the ranges, so it was left as is.
