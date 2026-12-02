FAIL

# Tie-out: job27 e1b7e31e.html (md5 e1b7e31e88acf48d271f2f43b808183a), round 2

Scope: the figures this job changed. The unchanged figures equal the accepted cf1473d3 cell for cell, which proves them the same, not correct; they were not re-tied here.

## Program rows (tie_out.py, after test_tie_out.py TESTS: PASS (1271))

| id | figure | shown | source | recomputed | diff |
|---|---|---|---|---|---|
| F01 | ARC price 2027B | 199 | Class_Data.xlsx (542d634b), 2027 Projections!M20 | 199 | 0 TIED |
| F02 | ARC coach cost Apr (1 coach, 6 students) | 390 | 2027 Projections!J20 | 390 | 0 TIED |
| F03 | ARC coach cost Dec (1 coach, 4 students) | 390 | 2027 Projections!J20 | 390 | 0 TIED |

## Counts recomputed by my own programs (row counts; tie_out.py takes cells and GL only)

Source: Manual Log 37c427cf, sheet Master. Columns B to E, plus class date T, fee J as sums and notes R as a yes/no only.

| figure | shown | recomputed | result |
|---|---|---|---|
| 2026 ARC students Apr | 6 | 6 (7 rows, row 899 refund/cancel out) | tied |
| 2026 ARC students Dec | 4 | 4 (3 MANMALL, 1 WOOD) | tied |
| 2026 ARC students year | 10 | 10 | tied |
| 2026 ARC classes | 2 (Apr 1, Dec 1) | 2 under his Q6 | tied |
| 2026 ARC sales (kept, refund row in) | $2,159 (unchanged series) | $2,159 over 11 rows | tied |
| 2027B ARC sales | $1,194 / $796 / $1,990 | 6x199 / 4x199 / 10x199 | tied |
| 2027B LDW change | +$30.07 | 995 x 0.0302200 = 30.069 | tied |
| Prices KPI "566 held or booked in 2026 (Manual Log)" | 566 | 565 expected: December 31 holds the December ARC as 2 classes; his Q6 makes it 1 | OFF by 1 |

## GL (2026 YTD 101E, md5 94ae1ff9, POW)

| accounts | lines | debit | credit | credit - debit |
|---|---|---|---|---|
| 46201-30 | 15 | 0.00 | 21,179.00 | 21,179.00 |
| 46202-30 | 7 | 0.00 | 12,780.00 | 12,780.00 |
| 46205-30 | 11 | 0.00 | 0.00 | 0.00 |
| 46206-30 | 11 | 0.00 | 2,073.00 | 2,073.00 |
| 46209-30 | 11 | 0.00 | 0.00 | 0.00 |

No debit line on any POW 462xx-30 account. The page shows none of these as figures: they back the goal's "GL shows no refund" only as far as debits go.

## Misleading reads

- The Prices KPI 566: see the OFF row above (finding 1 in CHECKER FINDINGS r2.md).
- The 2027 Goals note (download row 3, and the on-screen note's first sentence) says 2026 classes and students are from REMS, but ARC's 10 and 2 come from the Manual Log (finding 2).
