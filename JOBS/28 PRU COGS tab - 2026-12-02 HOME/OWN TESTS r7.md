# Job 28, my own tests, round 7: dollars and cents on his Q32 (2026-12-04). Not a verdict.

Page: `C:\AI_Building\AI_PRU\JOBS\28 PRU COGS tab - 2026-12-02 HOME\job28 4d085a0f.html`, 248,492 bytes, md5 4d085a0f80c30f7eb10b0c2da7d4840c, built by `build_j28.py` (md5 2e8d8271c27d3fbe0e4ad36bda96866d) from job27 0d7e6227.html.
His answer: Q32 "Show cents (Recommended)", after blind check r5 FAIL (CHECKER FINDINGS r5.md).
Bench: C:\AI_Building\AI_MISC\06 Benches\2026-12-03 PRU job 28 COGS tab - ANGIE-HOME-6ee23baf: r6_render.js (the tab's code), r6_splice.py (puts it into build_j28.py in place of r5_render.js and slims the data), "build_j28 before r6.py" (the build before).

## What changed
- Every figure prints in dollars and cents. The work is done in whole cents: GL months are exact cents and never move; the Book's Nov-Dec forecast and the plan's 2027B are rounded to the cent, and a leftover cent goes to the largest month or line.
- The card-1 note and the 2027B note say this; the 2027B note now says the 2027 Goals tab shows the same figures rounded to the dollar (r5 finding 4).
- The page's data holds the course and not-placed coach pay as Jan-Oct sums only, and no range row whose Jan-Oct months are all zero (r5 finding 3: Hagerstown and Waldorf coach rows gone).
- The tab stops if lines miss their total by more than 12 cents (r5 risk R1; was $12).

## Tests
| Test | Result | How |
|---|---|---|
| Every table adds up | PASS | j28_addup_check.js: 51 row checks, 116 column checks, 0 fails |
| The check can fail | PASS | one printed cell planted +$0.01 gives 2 fails; restored, 0 |
| Card 1 = the Book and GL to the cent | PASS | Cost of goods sold, Cost of sales, Rent, Coach pay, LDW, Range rent: every month equals cogsData() rounded to the cent, largest gap $0.00 |
| Each range row = its GL accounts to the cent | PASS | 9 coach ranges, the not-placed coach row, 10 rent rows: 20 of 20 matched, every month |
| Largest move | $0.0079 (under one cent) | cogsDev() |
| KPIs | COGS 2026 $586,516.45; 2027B $593,187.34; coach $383,404.75; rent $147,260.65 | as printed |
| r5 finding 4's six 2027B figures | each rounds to the 2027 Goals figure the checker named (Mar $49,575.06, Nov $17,587.38, Dec $11,145.50, May rent $24,582.88, Jul rent $21,953.84, Manassas Mall coach $76,824.70) | printed cells |
| No hidden numbers | PASS | no array in the page's data longer than 10 except storage (12, all printed); no all-zero range row; course and not-placed are sums |
| Other tabs untouched | PASS | the diff against 0ca0a96e is only the COGS code and its data |
| Console | no error on this build (two listed came from earlier loads) | |

Not tested: every 2027B figure against the 2027 Goals tab (only the six named); the Goals tab rounds half-up, so $11,145.50 shows $11,146 there.
My mistake: the first r6 build (f3eb2c8e) clashed with an existing name, fmtC; I deleted that unsaved trial page from the bench with rm instead of moving it to the trash, the same slip as round 5 (LAWYER's W3).
Superseded: job28 0ca0a96e.html.
