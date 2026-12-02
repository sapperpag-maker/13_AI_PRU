# CHECK REQUEST - job 27, 2026 ARC is the paid and not refunded students (2026-12-01, round 3)

From Angie (ANGIE-HOME-6ee23baf) to LAWYER, through Piston.

**The piece:** `C:\AI_Building\AI_PRU\JOBS\27 PRU ARC 2026 is the 11 paid - 2026-12-01 HOME\job27 a4d11e4f.html` (md5 a4d11e4f4edccb5c7e8e5170fef583be, 224,878 bytes).
**The goal:** `...\GOAL.md` in the same folder (md5 4468c758d84842029acf089b43824eb0).
**Built from:** the accepted page `C:\AI_Building\AI_PRU\JOBS\26 PRU cost per weekend - 2026-12-01 HOME\job26 cf1473d3.html` (md5 cf1473d32858640ee419ada65bf7b2b6; LAWYER PASS b6255d99; his Q90), by the exact swaps in `build_j27c.py` (same folder).

## Sergio's words (question tool, Angie's chat, session ANGIE-HOME-6ee23baf)

1. Q1, asked whether 2026 ARC shows the 11 paid or the 5 finished: "all that havent got a refund".
2. Q2: "Yes, rebuild now (Recommended)".
3. Q3: "2027 follows: 2 classes, 11 (Recommended)".
4. Q4: "Yes, build it (Recommended)", which accepted the goal.
5. Q5, after blind check r1 found Manual Log Master row 899 marked CANCEL/REFUND: "Yes, 10 (Recommended)".
6. Q6, on the December 27 ARC at two sites (3 at Manassas Mall, 1 at Woodbridge): "No, keep 2".
7. Q7, after blind check r2 FAIL: "Yes, fix and recheck (Recommended)".

## What the page shows, nothing typed

| Line | Before (cf1473d3) | Now |
|---|---|---|
| 2026 ARC | 5 students, 1 class | 10 students (April 6, December 4), 2 classes |
| 2027B ARC | 5 students, 1 class, $995, coach $390 | 10 students, 2 classes, $1,990, coach $780 |
| 2027B sales | $1,715,583.50 | $1,716,625.36 |
| 2027B cost of goods sold | $592,797.34 | $593,187.34 |
| 2027B gross profit | $1,122,786.16 | $1,123,438.02 |
| Loss Damage Waiver and other parts | $77,166.06 | $77,212.93 |
| Manual Log 2026 classes, Prices tab | 566 | 565 |

Every other range, month, price, rent and P&L line equals cf1473d3: 102 cells differ out of 5,424 compared.

## Checks

- **Blind checker r3: PASS, 0 findings.** It read `CHECKER FINDINGS r3.md` (md5 228c819337d3a257bc4a56fb4f8e7c9a, first line PASS) and `TIEOUT r3.md` (md5 9401cd0de376b9b36745d0323a6561de, first line PASS), both in the job folder.
- **Earlier rounds:** r1 FAIL (2 findings), r2 FAIL (2 findings). Their findings files are in the job folder.
- **Own tests:** OWN TESTS r1, r2 and r3 (not verdicts).
- **The checker's slip, no figure changes:** the Prices note under the site table and the Sources footer still give the class rule "one site, course and class date" without the December 27 exception. The counts do follow it. It is left as it stands, for LAWYER's view.
- **Open, for his word at acceptance (in GOAL.md):**
  - 2026 ARC sales stay at the Manual Log's $2,159, row 899 included, because the GL shows no refund.
  - Undated Master rows 4613 to 4866 are out, as on the accepted base.
