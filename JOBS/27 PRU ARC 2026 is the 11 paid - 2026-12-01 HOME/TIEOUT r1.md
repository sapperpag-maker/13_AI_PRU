FAIL

# TIEOUT: job27 c683d876.html (md5 c683d87697e06884a95bfdf55f5a7bfa), ARC figures that changed

Program: tie_out.py, run after test_tie_out.py (TESTS: PASS (1271)). Program result: RESULT: FAIL (12 of 15 rows not TIED). All 12 are NO SOURCE in the program's own sense: they are counts of Master rows or products, and no single cell holds them. I recomputed each one with my own programs on this bench (arc_log.py, arc_notes.py, and the in-page diff). Scope: the figures the job changed. Everything else equals the accepted base, cell for cell (5,424 cells compared).

| id | figure | shown | source | recomputed | diff |
|---|---|---|---|---|---|
| F01 | ARC price 2027 | 199 | Class Data 2027 Projections!M20 | 199 | 0 TIED |
| F02 | ARC coach April (2 coaches) | 580 | 2027 Projections!I20 | 580 | 0 TIED |
| F03 | ARC coach December (1 coach) | 390 | 2027 Projections!J20 | 390 | 0 TIED |
| F04 | 2026 ARC students | 11 | Master, ARC rows with a 2026 class date | 11 rows; 1 of them (row 899) noted CANCEL/REFUND, so 10 by "no refund" | FINDING 2 |
| F05 | 2026 ARC classes (2027 Goals) | 2 | Master site + class code + class date | 3 | OFF by 1, FINDING 1 |
| F06 | ARC 2026 April students | 7 | Master | 7 (6 without row 899) | FINDING 2 |
| F07 | ARC 2026 December students | 4 | Master | 4 (3 MANMALL, 1 WOOD) | 0 |
| F08 | ARC 2026 sales $ | 2,159 | Master Total Fee sum | 2,159 | 0 |
| F09 | 2027B April sales | 1,393 | 7 x 199 | 1,393 | 0 |
| F10 | 2027B December sales | 796 | 4 x 199 | 796 | 0 |
| F11 | 2027B year sales | 2,189 | 11 x 199 | 2,189 | 0 |
| F12 | 2027B coach | 970 | 580 + 390 | 970 | 0 |
| F13 | 2027B GP ARC and Other | 1,219 | 2,189 - 970 | 1,219 | 0 |
| F14 | 2027B margin | 55.7% | 1,219 / 2,189 | 55.69% | 0 |
| F15 | ARC tab 2026 classes | 3 | Master | 3 | 0; clashes with F05 on the same page |

## GL, 462xx-30, store POW, 2026 YTD (January to September), sums only

| account | credit lines | credit | debit lines | debit | journal |
|---|---|---|---|---|---|
| 46201-30 | 5 | 21,179.00 | 0 | 0 | Repeating |
| 46202-30 | 4 | 12,780.00 | 0 | 0 | Repeating |
| 46205-30 | 0 | 0 | 0 | 0 | Repeating |
| 46206-30 | 2 | 2,073.00 | 0 | 0 | Repeating |
| 46209-30 | 0 | 0 | 0 | 0 | Repeating |

No account has a line per student, so a single refund cannot be seen here. December 2026 is outside the GL's months.

## Misleading reads

- The 2027 Goals note names the class data (REMS) as the source of the 2026 students; for ARC it is now the Manual Log (finding 3).
- One page carries two 2026 ARC class counts, 2 and 3 (finding 1).
- The goal says the Manual Log shows no refund; row 899 reads CANCEL/REFUND (finding 2).
