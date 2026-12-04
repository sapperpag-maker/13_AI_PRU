# Job 28, my own tests, round 3 (2026-12-03). Not a verdict.

Page: `C:\AI_Building\AI_PRU\JOBS\28 PRU COGS tab - 2026-12-02 HOME\job28 f8bfb6c0.html`, 244,202 bytes, md5 f8bfb6c0e6427a2ebea1e8f4518f08fb, built by `build_j28.py` from job27 0d7e6227.html. It carries round 2's repairs (`OWN TESTS r2.md`, findings 4-8) and now the storage repair, findings 1-3 of `CHECKER FINDINGS r1.md`, on his Q23 "Yes, fix it now (Recommended)", after Rick's answer of 2026-12-03 (his claim: no 2026 ledger line names storage at Woodbridge or Clarksburg; Manassas Mall $650 every month in 78511-30).

Storage card now:
- By month, 2026: Manassas Mall $650 each month Jan-Oct, inside its rent account; Nov-Dec inside the Book's rent forecast. Paid Jan-Oct $6,500.
- Per range: paid 2026 Jan-Oct, storage a year on the plan, and a status. Manassas Mall $6,500 paid, $7,800 on the plan. Woodbridge and Clarksburg: nothing paid, $2,500 and $1,800 on the plan, marked "no 2026 payment found".
- The false line "it is inside the rent above" for all three is gone.

| Test | Result | How |
|---|---|---|
| Build checks | PASS | each Jan-Oct month of 78511-30 = $650 + whole $375 weekends; each month of 78502-30 a whole multiple of $925, of 78518-30 of $715 |
| 2. Each month = the Book | PASS | cogsData(): 0 fails, all 12 months |
| 4. Other tabs equal job27 | PASS | same hashes as round 2 in both pages: 1d04da27a4e2, 97d8153506a8, 41ce8b13a9e7, fcb5ac379781 |
| 1, 3, 5 | unchanged | data, range detail and 2027B code untouched since round 2 |

Superseded: job28 c851b2bf.html (round 2).
