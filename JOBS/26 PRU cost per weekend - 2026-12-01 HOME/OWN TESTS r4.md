# Job 26 - Angie's own tests, r4, on job26 810d4c3e.html (2026-12-01)

Not a verdict (R-0012). Piece: job26 810d4c3e.html, md5 810d4c3e8c9ac56ab4d753b0233eac6f, 224,206 bytes; build_j26.py from job25 dec4131e.html, book md5 5dd00c6bb42f63a2931582f61711c905, class data md5 3b6c96821e3ed93f5d5c9a2ae2b7349b.

New in r4: checker r3's two notes (item 11); Q76 (item 9); Q77 (item 10).

| Test | Result |
|---|---|
| 9. Loss Damage Waiver row | 77,158.09 = 1,638,248.25 class fees × 0.0470979 (75,481.02 ÷ 1,602,640.00); Loss Damage Waiver 49,507.82 (3.02%); other parts 27,650.28. PASS |
| 10. Extra classes | 21: Woodbridge 2-Wheel 1, Fairfax 2-Wheel 1, Virginia Beach 2-Wheel 9, Clarksburg 2-Wheel 9, Woodbridge First Ride 1. Students: Virginia Beach 2-Wheel 434 → 459.71, Clarksburg 407 → 429.74, Woodbridge 2-Wheel 554 → 552.86, Fairfax 348 → 347.14, Woodbridge First Ride 35 → 40.33. No other unit moved. PASS |
| 2. Stafford 2-Wheel +2 classes in April | class fees +7,779.54; Loss Damage Waiver row +366.40 = 4.7098% of it; cost 0 in every range; students +21.06 (the 2 extra classes at 10 sit in the months with a surplus over 2026, so the months' students per class shift it by 1.06); back to start after removing. PASS, the 1.06 noted |
| 11. Notes | "other parts and range aid" found 0 times. PASS |
| 5. 2026 unchanged from r3 | diff_extra.py r3 page against r4: no 2026 cell changed; totals add by year and month. PASS |
| 4. Margin | 62.83% in 2026 against 64.43% in 2027B; sales 1,660,571.02 against 1,715,406.35; gross profit 1,043,304.57 against 1,105,179.90. PASS |
| 1, 8. Cost | cost of goods sold 2027B 610,226.45, as in r3 (classes do not move cost); aides 30,750. PASS |
| Rick's files | bad = []. PASS |
| 7. Console, characters, codes | no console message; 0 odd characters; code scan 0 on the page and build_j26.py. PASS |

2027 Operating Profit, page row 82: 322,834.47. Seen, not a fault: 4 ranges (Manassas Mall, Colonial Heights, Stafford, Newport News) and ARC still show a lower 2027 margin than 2026.
