# Job 26 - Angie's own tests, round 1 (not a verdict)

Page: `C:\AI_Building\AI_PRU\JOBS\26 PRU cost per weekend - 2026-12-01 HOME\job26 e19ad186.html`, md5 e19ad186ed9712761822797af18159ae, 221,378 bytes (bench: `C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 cost per weekend - ANGIE-HOME-W30b\out\job26 TEST2.html`).
Goal: GOAL.md in this folder, md5 207a1d2e7ccdbc8475100a96285105e6 (his Q68 "Build it (Recommended)").
Built by `...\prog\build_j26.py` from job25 dec4131e.html (asserts its md5), with:
- Rick's round 19 budget book, `C:\AI_Building\AI_Financials\04 Budget\2027\06 All companies and Consolidated\2026-12-01 r32 round 19 service - rick RICK-HOME-dfb37107\02 - 2027 P&L and Balance Sheet Budget.xlsx`, md5 5dd00c6bb42f63a2931582f61711c905, sheet PRU P&L, read by `prog\book_r19.py`;
- the class data, `C:\AI_Building\AI_MISC\06 Benches\2026-11-29 PRU 2026 classes by site and type - ANGIE-HOME-W29\data\Sergio PRU Class Data 2026-11-30.xlsx`, md5 3b6c96821e3ed93f5d5c9a2ae2b7349b, sheet Sergio 2026, Course Code, First Date, Site, Status only, counted by `prog\weekends26.py`: 523 classes (equal to the page's 523), 268 range-weekends.
Run at http://localhost:8826, 2026-12-01, local storage empty. TEST1 (md5 eababa0a) was replaced: see "Found and fixed".

| Test | Result |
|---|---|
| 1 fresh load | Each range's 2027 coaches and rent = its 2026 cost per weekend × its 2026 weekends, to the cent, all 9. 2026 coach cost adds to the book's $421,005.32; the cost with no range spread over the ranges is $57,284.07 ($49,390.57 with no type + $7,893.50 of BRC2 with no site). 2026 rent adds to $165,511.13. Row 16 = coach + range aid, row 17 = rent, row 72 = 0, row 18 = 16 + 17, every month. 2027 sales every month = job 25's and round 19's. Coach = sum of the units'. Download for Rick: no stop. |
| 2 classes typed in | Woodbridge 2-Wheel, June, +2: range sales +$8,251.65, its year's cost +$0.00, margin 57.39% → 58.83%. Other ranges unchanged. |
| 3 a weekend typed | Woodbridge 35 → 36: cost +$2,871.70 = its 2026 cost per weekend; sales unchanged; other ranges unchanged; P&L rows 16 + 17 move by the same. Typed in the page's own box: Total cost of goods sold $583,226 → $586,098, weekends 268 → 269; emptied, back to 35. A range typed to 0 classes keeps its cost (Stafford, 17 weekends × $2,332.28). |
| 4 margin up | 2026 64.68% → 2027B 65.50%. Cost of goods sold $586,516.45 → $583,226.45; gross profit $1,074,054.57 → $1,107,330.58. |
| 5 the book's 2026 and shares | 2026 rows 14, 16, 17, 24, 25, 33, 60, 80, 103 equal round 19 (row 17 carries the rent, row 72 is 0). The 19 share-of-sales lines = 2026 line ÷ $1,660,571.02 × month's sales, every month. Rows 27, 33, 37, 50, 52, 57, 58, 60, 62, 67 equal round 19 every month; row 55's year equals it. Operating expenses $810,371.28 = the book's $979,744.94 less its rent $169,373.66. |
| 6 planted fault | A copy where coach cost follows classes (plant6.html): test 2's cost moved +$1,831.88. Caught. |
| 7 console, characters, codes | No console message. All 4 tabs: 0 "Ã", "Â", "â€", U+FFFD. `code_scan.py`: 0 codes in the page, the 4 programs and GOAL.md. |

## Found and fixed
- TEST1 moved $9,453.84 of 2027 Loss Damage Waiver into "other parts". The book's 2026 adds that much to the October-December line of the 2026 gap, and the page carried "other parts" from it. The row stayed $70,000, but the months moved, and Bad Debts with them ($3.00 off the book). Q65 is about 2026, so in TEST2 the 2027 split stays as accepted in job 25: Loss Damage Waiver $48,973.19, other parts $21,026.81.

## What these tests do not cover
- The real downloaded xlsx and CSV files (rickFiles and plannerSheets only, through the test hook).
- Phone width.
