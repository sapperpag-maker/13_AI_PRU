# Job 26 - Angie's own tests, round 2 (not a verdict)

Page: `C:\AI_Building\AI_PRU\JOBS\26 PRU cost per weekend - 2026-12-01 HOME\job26 27edef1a.html`, md5 27edef1a221ace7f44003ecade2f3c44, 221,325 bytes (bench `out\job26 TEST3.html`).
Goal: GOAL.md, md5 df3f026f67667db5b9e4404974261efe, with his Q69 and Q71 in items 2 and 6 and tests 1 and 5.
Repair of the checker's r1 FAIL (CHECKER FINDINGS r1.md). Built by the same `prog\build_j26.py` with one block added after the row 72 line: 2026 rows 18 and 20, 78 and 80 move by the book's 2026 rent, by month and in the year.

| Check | Result |
|---|---|
| Only the 2026 year data changed | `prog\diff_extra.py` on TEST2 and TEST3: text outside the src-extra data equal; inside it, only 2026 rows 18 (421,005.32 → 586,516.45), 20 (1,239,565.70 → 1,074,054.57), 78 (165,511.13 → 0), 80 (934,018.15 → 768,507.02). No other key changed. (The 53-byte drop in size is number printing in the rewritten data.) |
| The 2026 totals add up | Year and each of 12 months: 18 = 16 + 17; 20 = 14 - 18; 80 = 30 + 38 + 69 + 78; 82 = 20 - 80, each to 0.005. Row 82 stays the book's 305,547.55. |
| Every figure as in r1 | TEST2 and TEST3 side by side, local storage empty: planAgg, gpBlocks with goalsCompare, budget, plannerSheets, rickFiles equal (time stamps left out). So r1's tests 1-6 hold as written. |
| F1 | Goal item 2 now says $57,284.07, which r1 test 1 found to the cent. |
| Test 7 | No console message; 0 "Ã", "Â", "â€", U+FFFD; `code_scan.py`: 0 codes in the page, GOAL.md, build_j26.py and diff_extra.py. |

Not covered: the real downloaded files; phone width.
