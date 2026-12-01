# Job 24 - Angie's own tests, round 1 (not a verdict)

Page: `C:\AI_Building\AI_PRU\JOBS\24 PRU margin and characters - 2026-11-30 HOME\job24 72d97ad0.html`, md5 72d97ad0b9f6c7fa6808e41a5060a0f3, 215,089 bytes. Bench copy: `C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 24 margin - ANGIE-HOME-W30b\out\job24 TEST1.html`.
Built by `...\prog\build_j24.py` from job23 9ebfda00.html (md5 9ebfda007569248e223a6164ff53a5f3): 21 exact swaps, each found once.
Class data: `C:\AI_Building\AI_MISC\06 Benches\2026-11-29 PRU 2026 classes by site and type - ANGIE-HOME-W29\data\Sergio PRU Class Data 2026-11-30.xlsx`.
Run in the browser at http://localhost:8824, 2026-11-30, nothing typed (the default plan).

| Test | Result |
|---|---|
| 1 characters | 48 views (4 tabs, every list choice, every Months panel) and Download my edits: 0 "Ã", "Â" or "â€". First line `<meta charset="utf-8">`; browser reads UTF-8. Could fail: job 23's page on the same server reads as windows-1252 and shows "DRAFT Â· not accepted". |
| 2 2026 by range | `test_j24.py` rebuilds every block's 2026 coach cost and rent from the page's data; `check_j24.js` compares: 0 fails. Coach adds to $427,937.70, rent to $164,739.64, rows to $1,058,439.84 (shown $1,058,440). |
| 3 margins | Every margin and change on the total and 12 rows matches gross profit ÷ sales to 0.1 point: 0 fails. Total 64.1% to 64.7%, +0.6 points. |
| 4 nothing else | 2026 and 2027 sales, classes and students identical to job 23 on the total and every row. Rick's detail file: 120 lines differ, all 2027 2-Wheel cost_of_sale and gross_profit; figures-by-month file identical. Download my edits: only coach cost and gross profit lines, and the 2027 Goals sheet's table. Text changes: the 21 swaps of build_j24.py. |
| 5 planted fault | Woodbridge 2026 rent left unscaled: test 2 reports 2 fails (its rent and its gross profit). |
| 6 console, codes | No console error. Class-code scan of the page, expected.json and the three programs: 0 codes (self-test finds a planted code). |
| 7 coach mix | `coach_mix.py` counts, from the class data, each range's 2026 2-Wheel classes by number of coaches (counts only). Every 2027 unit's coach cost by month matches the rebuild to the cent: 0 fails. 2027 2-Wheel coach $362,598.54; all 2027 coach with ARC and range aid $420,653.54 (job 23: $515,205). |

Range mix used (one coach, two coaches; page's 2026 classes): Clarksburg 45/0, Colonial Heights 1/34, Fairfax GMU 0/32, Manassas GMU 30/10, Manassas Mall 0/59 (4 with three), Newport News 75/2, Stafford 3/19, Virginia Beach 48/0, Woodbridge 0/50 (1 with three).
