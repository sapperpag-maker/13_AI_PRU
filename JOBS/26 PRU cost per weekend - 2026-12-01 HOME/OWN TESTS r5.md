# Job 26 - Angie's own tests, r5, on job26 af093a60.html (2026-12-01)

Not a verdict (R-0012). Piece: job26 af093a60.html, md5 af093a60a3ff25eee13744ae4094fbe7, 222,955 bytes; build_j26.py from job25 dec4131e.html, book md5 5dd00c6bb42f63a2931582f61711c905, class data md5 3b6c96821e3ed93f5d5c9a2ae2b7349b.

New in r5: his Q79 "All in Salaries, no $3,750 (Recommended)". The range aides are out of cost in both years and back in Salaries; no flat $3,750; Rick's files carry no range aid line. Round 4 (810d4c3e) is superseded, and its check was stopped before a verdict.

| Test | Result |
|---|---|
| 5, 8. 2026 against the r2 page (27edef1a, before the aides) | diff_extra.py: no 2026 row changed, no other key changed; 18 = 16+17, 20 = 14−18, 80 = 30+38+69+78, 82 = 20−80 add to 0 by year and month. PASS |
| 1. Ranges, fresh load | Each of the 9 ranges: 2027 coaches + rent (Download for Rick) = its 2026 cost per weekend × its weekends = its 2026 coaches + rent, to the cent; cost26 holds coach, rent, weekends only. PASS |
| 1, 8. Cost of goods sold 2027B | coaches 413,965.32 (ARC 390 in it) + rent 165,511.13 = 579,476.45 = r4's 610,226.45 − 30,750. Gross profit 1,135,929.90 on sales 1,715,406.35. PASS |
| 8. Download for Rick | "range aid" and "aide" found 0 times. PASS |
| 9. Loss Damage Waiver share | gapShare26 = 0.0470979, as r4; class fees 1,638,248.25, as r4. PASS |
| 11. Words | "range aid" or "aide" only in code comments and one note: "Range aides are paid in Salaries, not here." PASS |
| 7. Console, codes | no console message; code scan 0 on the page and build_j26.py. PASS |

Not re-run in r5: tests 2, 3, 6 and 10 by hand. The class and weekend code they touch has not changed since r4, apart from removing the aide terms. 2027 row 33 is not shown on the page; the code takes Rick's row (the aide subtraction is gone), so it is not counted here. Left to the checker.
