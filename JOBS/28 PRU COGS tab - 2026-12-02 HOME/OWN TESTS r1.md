# Job 28, my own tests, round 1 (2026-12-03). Not a verdict.

Page: `C:\AI_Building\AI_PRU\JOBS\28 PRU COGS tab - 2026-12-02 HOME\job28 2b3e6d04.html`, 238,425 bytes, md5 2b3e6d0411b2899b7f854b0d8bbda189.
Built by `build_j28.py` (this folder) from job27 0d7e6227.html (md5 0d7e622707d1a18f956750acbd58ffe6) by exact swaps.
Data from the bench `C:\AI_Building\AI_MISC\06 Benches\2026-12-03 PRU job 28 COGS tab - ANGIE-HOME-6ee23baf`: `cogs_by_range.py` → cogs_by_range.json, `coach_counts.py` → coach_counts.json.
Run in the app's browser from a copy on that bench (site\job28.html, same md5), served on 127.0.0.1:8829.

| Test (GOAL.md) | Result | How |
|---|---|---|
| 1. Each 2026 actual month: each group = its GL accounts to the cent | PASS | cogs_by_range.py: 53 of 53 accounts' Jan-Oct equal the "October 2026 YTD" column of PL PRU 10-26.csv (md5 3337860a); groups by month on the page: coach 2,875.00 … 32,670.00 (Jan-Oct 383,404.75), LDW 6,688.54, rent 5,361.00 … 14,989.95 (147,260.65), as in Rick's tables (bd057366) |
| 2. Each 2026 month: total = the Book's line | PASS | in the page, cogsData(): Cost of sales and Rent equal budget book rows 16 and 17 (m26) in all 12 months to the cent, 0 fails; year 421,005.32 and 165,511.13 |
| 3. Range detail adds up to its group | PASS | in the page: ranges + "not placed on a range" + LDW + forecast = Cost of sales, and ranges + Rent-Other + forecast = Rent, all 12 months, 0 fails |
| 4. Every other tab equals job27 0d7e6227 | PASS | rendered HTML of Students and Classes, Prices, 2027 Goals and New initiatives (tab bar left out) hashed in both pages: identical (17ad826b9a78, 57ca241ab9e3, abdb91c0aabb, bd44c60ee767) |
| 5. 2027B = the planner's own cost | PASS | the tab's 2027B cost of goods sold $593,187 equals the 2027 Goals Total row's; it is planAgg's coach + aid and rent, the same figures the P&L's rows 16 and 17 take |

No console errors. Coach counts by range sum to the claim check of 2026-12-02: one coach 183, two or more 231, none 2.

Found and fixed in this round: the storage note's source name was empty (read from R3.srcLog); the Book line now names both books; a note says the plan carries no Loss Damage Waiver cost in 2027B.
Superseded build in this folder: job28 edddd4fc.html (before those three fixes); not saved.
