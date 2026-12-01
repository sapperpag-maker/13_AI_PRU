# Job 26 - Angie's own tests, r3, on job26 58127731.html (2026-12-01)

Not a verdict (R-0012). Piece: job26 58127731.html, md5 58127731093f38b4fada6ca0209b4fdf, 222,266 bytes; built by build_j26.py (bench ANGIE-HOME-W30b) from job25 dec4131e.html, Rick's round 19 book md5 5dd00c6bb42f63a2931582f61711c905, class data md5 3b6c96821e3ed93f5d5c9a2ae2b7349b. New: prog\aide26.py reads PRU P&L row 326 (Range Aide), $30,750, months 500, 750, 3,500, 2,750, 4,250, 3,500, 3,500, 3,500, 2,500, 2,750, 2,000, 1,250.

What changed from r2 (27edef1a): his Q72 and Q75, range aides at $114.74 per weekend in each range, out of Salaries.

| Test | Result |
|---|---|
| 8. Aides, fresh load | 30,750.00 in all; each of 9 ranges = 114.7388 × its weekends to the cent; Loss Damage Waiver block cost 0. PASS |
| 8. 2027 rows | 16: 444,715.32 (417,715.32 − 3,750 + 30,750); 17: 165,511.13; 18: 610,226.45; 33: 290,045.45 (322,332.95 − 32,287.50); 38: 350,402.17; 80: 778,083.78; 82: 302,246.80. PASS |
| 8. 2026 rows (diff_extra.py, r2 page against this one) | Only 16 (+30,750), 18 (+), 20 (−), 33 (−), 38 (−), 80 (−) changed, each by 30,750; 18 = 16+17, 20 = 14−18, 80 = 30+38+69+78, 82 = 20−80 add to 0 by year and month; Operating Profit 305,547.55 = book. PASS |
| 1. Ranges, 2026 against 2027 | Each range's 2027 cost = its 2026 cost (coaches, rent, aides); 2026 ranges add to 617,266.45 = row 18. PASS |
| 3. One more weekend, Manassas Mall | +2,438.14 = its 2026 cost per weekend (coaches + rent + 114.74); no other range moved; back to start after emptying. PASS |
| 4. Margin, nothing typed | 62.8% in 2026 against 63.9% in 2027B. PASS |
| 8 (goal item 8). Download for Rick | bad = []. PASS |
| 7. Console, characters, codes | No console message; 0 odd characters; code scan 0 on the page, build_j26.py and aide26.py. PASS |

Not re-run in r3: test 2 (classes move sales, not cost) and test 6 (planted fault); the cost code they touch is unchanged but for the aides line. Seen, not a fault: with nothing typed, 4 of the 9 ranges (Manassas Mall, Colonial Heights, Stafford, Newport News) and ARC show a lower margin in 2027B than in 2026; the total rises.
