# CHECKER FINDINGS r2 - job 23, blind check of job23 TEST4.html (2026-11-30)

The blind checker (R-1875) that Angie (ANGIE-HOME-W30b) launched returned the hand-back below as text. Angie filed it here word for word. The checker did not build the piece. Its bench: C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 23 blind check r3 - ANGIE-HOME-W30b-C\

---

PASS

MD5 I MEASURED: job23 TEST4.html = 9ebfda007569248e223a6164ff53a5f3 (matches the launch; 210,684 bytes). Also TEST2 = 81968273a5ed1e85f02f4ca7d9b84bd6, job22 011333f1.html = 011333f1a3758c9db970196538733c48, job 21 out_2026_TEST4.json = 3e266bdf61e4a15cba149bd26d6bfe0b, Manual Log v3 = 76f72b925241eaa7e0c51e5e2ebdcb80. The builder's out\base.html has the same md5 as job 22 (011333f1...). I used it as the job 22 page served on :8823.

THE ELEVEN TESTS
1. PASS. I compared Results by range (goalsCompare in the browser) with job 21's detail, summed in Python (p10). Each row is c26/n26:
   - Manassas Mall 87/845; Woodbridge 72/663; Fairfax 32/336; Manassas GMU 40/286; Colonial Heights 48/490.
   - Stafford 30/262; Newport News 93/618; Virginia Beach 64/443; Clarksburg 56/412.
   - ARC and Other 1/5. This is job 21's ARC, filed at Manassas Mall, plus the site-less HD and All rows.
   - The rows add to 523 and 4,360. All rows match.
2. PASS. I rebuilt PLAN0 unitMonths by site in Python (p04) and compared them with the page's c27:
   - Clarksburg 65; Colonial Heights 48; Fairfax 33; Manassas GMU 40; Manassas Mall 87.
   - Newport News 92; Stafford 30; Virginia Beach 73; Woodbridge 74; ARC 1.
   - Total 543. planAgg cls = 543.
3. PASS. I rebuilt each range in the browser with my own code from UNITS, the state, R3 prices, caps, coach rates, rent, weekends and the DISC27 values I counted, without the page's functions:
   - For the 9 ranges × 12 months, sales, coach, rent and GP match gpBlocks with a largest difference of 0.
   - The blocks add to the total within 4.4e-11.
   - The total equals P&L rows 13, 16 and 72 for every month within 2.9e-11: sales 1,673,081.35, coach 515,205, rent 169,373.66, GP 988,502.69.
   - ARC and Other: 995 / 390 / 0 / 605.
4. PASS.
   - Text diff of TEST2 against TEST4 (p07). The only changes are:
     - line 120 PLAN0, both unitMonths and spc. spc follows one rule on all three pages: round half up of n26 × c27 / c26, ÷ c27, with 0 mismatches over 300 cells (p09);
     - the DISC27 constant and its comments, and the unit fee line (item 9);
     - the Discounts card title and note (item 9);
     - one Rick line for revenue_manual_log (item 10).
   - 2026 against job 22, the same dump run on both pages:
     - Hashes match for every 2026 Total sales series (each class × month), for all of 2025 (every range, class and measure), and for the Rick detail 2026 rows (860) and byMonth 2026 rows (12).
     - Results by range totals are the same: c26 523, n26 4,360, s26 1,651,117.18, gp26 1,058,439.84.
     - The 2026 Total students and classes do differ, as goal item 7 allows (BRC2 n 137→126, c 19→15; IME n 78→75, c 34→30).
   - Console: no messages, before and after every interaction.
   - Class-code scan: 0 (method below).
5. PASS. I planted the fault in memory only: a copy of planAgg with the Manassas Mall|BRC2 unit moved off its site, fed to gpBlocks. My test-3 check flagged "Manassas - Mall", and ARC and Other went from 995 to 20,915. On the clean page it flagged nothing. Nothing was saved; localStorage still holds only pru-planner-theme.
6. PASS. I scanned the shown text of 46 renders: the 4 tabs, all 14 range tabs, and each range with the class filter set to IME and to BRC2. I also scanned plannerSheets() (106,322 characters).
   - "IME": 0 hits. The class select shows "First Ride", with IME as its value only.
   - "Start": 25 hits, all "start value", "start fill" or "start 498". None names the course.
7. PASS.
   - 2026 BRC2 and First Ride classes and students by range equal job 21. As c/n:
     - BRC2: Colonial Heights 1/6, Manassas Mall 8/80, Woodbridge 6/40.
     - First Ride: Colonial Heights 2/4, Manassas Mall 9/22, Newport News 7/11, Virginia Beach 3/8, Woodbridge 9/30.
   - ARC and Other 2026 BRC2 and IME: 0 in every month, for students and sales.
   - ARC and Other 2025 equals job 22: BRC2 n 114, $31,899; IME n 7, $495.
   - The note is shown: "...and the 2025 BRC2 and First Ride students and sales, which the log's summary files with no range".
8. PASS.
   - 96 month cells of the page's BRC2 and IME 2026 sales by range equal Master's Total Fee by site and Class Date month (p06, p12), with 0 bad. BRC2 includes BRC2P at Woodbridge.
   - ARC and Other 2026 BRC2 and IME sales are 0 in every month.
   - The 2026 total in every view is unchanged: the Trends total hash, goals s26 and the Rick 2026 rows all equal job 22.
   - The check can fail: my first run, with a wrong site-word map, reported 4 BAD.
9. PASS.
   - With nothing saved, total classes are 543.
   - 8+8 extras, spread by largest remainder (ties by month), then the holiday rule, give TEST4's PLAN0 exactly.
   - The same method with 13+13 extras gives job 22's PLAN0 exactly.
   - Rick detail 2027 classes = 543.
   - Rick byMonth 2027 sales = 1,673,081.3497 = sum of P&L row 13, with each month within 2.9e-11. f.bad is empty.
10. PASS.
   - 2-Wheel discount 75,945 / 3,890: BRCE 3,519 + BRCEM 363 + BRCES 8 rows; 65,611 + 9,377 + 957.
   - 3-Wheel discount 18,213 / 453: 3WBRE 373 + 3WBRM 80 rows; 14,544 + 3,669.
   - All 16 2-Wheel and 3-Wheel units: fees = n × (389 − discount), largest difference 0. Other types are at list price.
   - LDW = class fees × LDW_RATE, difference 0.
   - Total off = 3,873 × 19.523 + 428 × 40.205 = 92,820.97.
   - The Prices tab note reads "2027: $92,821 off".
11. PASS. There are 37 revenue_manual_log rows. By type and site:
   - BRC2: Manassas Mall 23,971; Woodbridge 11,718; Colonial Heights 2,223.
   - IME: Woodbridge 3,168; Manassas Mall 1,980; Newport News 1,188; Virginia Beach 792; Colonial Heights 693.
   - Total 45,733 = Master. The BI26F months also equal Master by month.
   - The other 2026 rows of both files have hashes identical to job 22.

FINDINGS: NONE.
Not findings, wording only (R-0802, R-1906):
- (a) The Discounts card table still lists Military and VIP claims only ($22,601 for 2027) beside "$92,821 off".
- (b) "÷" and "×" show garbled in the notes, and "Mar–Nov" in a unit's fSrc. This is the known missing-charset risk.

WHAT I DID NOT CHECK
- The PDF, xlsx or byte form of Download my edits. I read plannerSheets() as data only and did not download.
- The figures on the 2027 Goals and P&L tabs as rendered on screen. I checked the functions behind them.
- 2027 per-range students against any outside source (none is named).
- The 2025 figures against their source.
- I did not run pru-figures-tie-out's tie_out.py or figures.csv. My tie-outs were done by my own programs instead.
- The class-code scan is by shape only: a course or Master site code joined to digits, with a self-test that found made-up shapes. The Class column was never read, so real codes were not matched one by one.

FILES I WROTE (all in C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 23 blind check r3 - ANGIE-HOME-W30b-C\):
| File | Bytes |
|---|---|
| p01_structure.py | 646 |
| p02_load.py | 1,211 |
| p03_shape.py | 1,322 |
| p04_plan0.py | 3,468 |
| p05_master_counts.py | 1,044 |
| p06_master_sums.py | 2,441 |
| master_sums.json | 1,113 |
| p07_diff.py | 1,410 |
| p08_plan0_spc.py | 1,436 |
| p09_spc_rule.py | 1,603 |
| p10_j21_ranges.py | 1,227 |
| p11_outmd5.py | 280 |
| p12_test8.py | 1,930 |
| p13_scan.py | 1,675 |
| job22copy.html | 208,594 (a copy of the job 22 page, md5 011333f1) |

CLASS-CODE SEARCH OF MY OWN OUTPUT
- Count 0. p13_scan.py ran regex shapes (course code or site code with digits, digits with a course code, course code with a site code) over TEST4 and every bench file.
- A self-test made a code-like string at run time; the scan found it.
- I read my own printed outputs and this text by eye: no code appears.
- Master was read only in the columns Site, Course, WE Dt, Total Fee, Disc $ and Class Date.

MY MISTAKES
1. The first md5 call piped Get-FileHash into Format-List, a pipe on a run's output, against the launch.
2. I read job 22's GOAL.md and listed the job 22 folder, which the launch did not name as sources.
3. p12's first run mapped site words wrongly and reported 4 false BADs. I fixed the map, not the data.
4. Navigating to the file:// job 22 copy opened a new pane tab, tab-12, by accident. It is mine and still open. tab-11 is also mine and open. No other tab was touched.
5. Both rules answers were too long for the screen, and the app saved them itself to C:\Users\Sergio\.claude\projects\C--AI-Building-AI-PRU\8529ccc7-de38-495d-9cc2-81374b73bf78\tool-results\ (bi6h2r9oh.txt, b4bf3g4nc.txt). I did not save them. I read both whole, in parts of 150 lines or fewer, through to LOGGED (18:20:41 and 18:21:15 EST).
6. Ask 1 was REFUSED with --job All beside --act. I re-asked with --act review --what budget (R-0436).

BACKGROUND SHELLS: NONE STARTED.
TOKEN COUNT: UNRESOLVED.
