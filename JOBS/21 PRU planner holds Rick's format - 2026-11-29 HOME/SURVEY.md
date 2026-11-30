# Job 21 survey: first notes, 2026-11-29 (Angie, HOME)

Started on his answer to question 1 in Angie's chat, 2026-11-29: "Start job 21 (Recommended)".

## What the planner's last Rick export holds

These are the files from job 01, not yet the live job 19 page. Counted by program on 2026-11-29.

- `C:\AI_Building\AI_PRU\JOBS\01 PRU 2027 budget dashboard - 2026-11-19 HOME\PRU 2027 planner detail by type site month - for Rick.csv`: 1,030 data rows, headers `measure,class_type,site,month,value`, with no `year` column.
  - Holds 2027 by month for all six measures.
  - 2026 holds only year totals, in rows with month = "2026": revenue and students, 21 rows each by type and site. There are no 2026 classes, cost_of_sale, gross_profit or rent, and no 2026 months.
- `...\PRU 2027 planner figures by month - for Rick v2.csv`: 2027 only, with headers `month,class_fees_2027,ldw_2027,other_four_parts_2027,sales_2027`. There are no 2026 rows, and the headers are not the format's.

## What is missing against the format

1. A `year` column, and 2026 by month for every measure.
   - 2026 classes by site, type and month are now built in job 20, from the per-student export.
   - 2026 students and fees come from the same export. Their source is still to be chosen: the export, or the "2026 PRU Manual Log v3" Master sheet named in his answer 54 (job 17).
2. 2026 cost_of_sale, gross_profit and rent: source still to be found.
3. 2026 LDW and other by month: Rick's file `PRU 2026 SALES - source, categories, rebuild steps (from Rick).md` names GL accounts 47700 (LDW) and 46450 (Other). It covers only Jan-Sep, and there are no GL lines from October on.
4. The planner page itself has to export these files. The live job 19 page (47bbdafc) has not been read for this yet.

## Next

Read the job 19 page's data and its export button. List each missing figure's source, and put any figure no file holds to Sergio as a question.

## The live planner, job 19 page 47bbdafc (read by program, 2026-11-29)

The data sits in the page's script blocks `src-extra`, `src-pl` and `src-data`.

- **2026 classes and students by site, type and month:** `src-extra` r3.fill26 (c, s). Source: 2026_PRU_Manual_Log_v3.xlsx, md5 37c427cf.
  - Classes: 2-Wheel 446, 3-Wheel 64, BRC2 19, First Ride 34, ARC 2, **565 in all**. The month total (classes2026) is 566.
  - Students: 4,604.
  - These do not tie to the course summary's 496, nor to job 20's REMS count of 497. A choice for Sergio.
- **2026 by month for the whole company only:** `src-extra` years[row].m26, the 2026 budget workbook's figures (Rick's). Training 1,651,117.18 (row 13), Cost of Sales 427,937.70 (row 16), Rent 164,739.64 (row 72). Nothing by site or type: the planner's own note says "2026 coach cost and rent by range are not on file".
- **2026 LDW and other:** year amounts only (gapParts): LDW 26,518.37 (GL 47700-30) and other training income 8,323.95 (GL 46450-30). Not by month here. Rick's file has LDW by month for Jan-Sep only.
- **2026 rates on file:** coach cost per class by type, price26, rent rate per weekend and 2026 weekends by site. A cost or rent figure by site built from these would be a model, not an actual.
- **Export:** "Download my edits" writes an Excel workbook (sheet "2027 Goals" and others). There is no CSV export in Rick's format.

## Questions for Sergio

2. Which 2026 classes source the planner uses.
3. Where 2026 cost_of_sale and rent go.
4. Where 2026 LDW and other by month come from.

## His answers, Angie's chat, question tool, 2026-11-29

- Q2: "REMS count (Recommended)". The planner's 2026 classes come from the REMS export under job 20's rule.
- Q3: "Company total, site All (Recommended)". 2026 cost_of_sale and rent by month go under site All, type All, from the 2026 budget workbook's P&L rows 16 and 72.
- Q4: "Ask Rick for months (Recommended)". Rick is asked, through Piston, for the 2026 LDW and other income by month that his Book uses.

## 2026 LDW and other by month (Rick's answer to Q4, 2026-11-29; Jan-Oct checked by Angie)

Source: PL PRU MM.26.csv, column C (month) and column D (YTD), row 196 (46450-30, other) and row 197 (47700-30, LDW).
- Jan-Aug come from `H:\Shared drives\Accounting\000 Financial Statements - All Stores Monthly\2026 Financial Statements All Stores\2026-MM\00 - LS CSV Reports\`.
- Sep-Oct come from `C:\AI_Building\AI_Financials\01 Financial Statements\2026-10 Book\out\inputs\2026-MM\00 - LS CSV Reports\`.
- Angie read all ten months by program (bench prog\pl_months.py). Every month equals Rick's figure, and each YTD is the running sum.

| | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov F | Dec F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LDW | 798.61 | 1,948.28 | 6,773.26 | 8,519.82 | 5,453.49 | 1,058.34 | 894.49 | 529.17 | 542.91 | 235.76 | 1,298.68 | 685.74 |
| Other | 285.00 | 90.00 | 905.00 | 1,455.00 | 1,278.95 | 1,360.00 | 1,280.00 | 995.00 | 675.00 | 625.00 | 430.11 | 351.44 |

- Nov-Dec are Rick's forecast: the 2025 month x (Jan-Oct 2026 / Jan-Oct 2025). Angie re-did the arithmetic and it is right. The 2025 inputs (LDW Nov 2,712.08, Dec 1,432.05, Jan-Oct 55,871.80; other Nov 400.00, Dec 326.84, Jan-Oct 8,322.45) are Rick's claim, not yet checked.
- The planner's year amounts (26,518.37 and 8,323.95) are Jan-Sep YTD only, so October is missing from them.
- Circular-check finding: the Book's 2026 PRU Training is $1,660,571.02 (Rick's claim: 02, PRU P&L row 121). The planner's 2026 total (rick2026) is $1,651,117.18, a gap of $9,453.84. Not explained yet.
- The gap is explained (Rick, 2026-11-29). The current figure is $1,660,571.02, from the round 9 Book's 02 (f0d8a532, PRU P&L row 121).
  - The planner's $1,651,117.18 came from the 2026-11-21 planner workbook (02 PRU planner.xlsx, PRU-pl Y121), made before October was booked.
  - The difference is October's actual against its forecast (+8,681.67), plus Nov +523.03 and Dec +249.14.
  - Rick's current months add to 1,660,571.02, and the October PL CSV's 46xxx-47700 rows add to 125,719.76 (both checked by Angie).
  - So the planner's 2026 sales must be updated to these months in job 21.

## His answers 5-7, Angie's chat, question tool, 2026-11-30 (after "go ahead with job 21")

- Q5: "REMS by site, gap in All (Recommended)". 2026 revenue by site, type and month comes from REMS fees. For each type and month, the difference to the GL class fees goes in a site "All" row.
- Q6: "Leave 2027 untouched (Recommended)". Every 2027 figure, starting values included, stays as it is.
- Q7: "Same rule as classes (Recommended)". 2026 students = students with a result (I-* or COMPLETE) in the counted classes, as of 11/20. Angie's question said "about 4,231"; at the 11/20 cut-off the count is 4,173 (counted 2026-11-29, explore2.py).

## His answers 8-9, Angie's chat, question tool, 2026-11-30

- Q8: "GL by site (Recommended)". This replaces Q3 and Q5.
  - Jan-Oct 2026 revenue and cost of sales come from the GL per-site accounts, from the PL PRU MM.26.csv files: 46xxx income and 66xxx/67xxx cost of sales, column C.
  - Nov-Dec forecasts and rent go under site All. REMS gives only classes and students.
  - Jan-Oct Total PRU Sales = 1,524,940.58 and Cost of Sales (CSTSLS) = 390,093.29 (bench prog\gl_accounts.py).
- Q9: "Count it as Fairfax GMU (Recommended)". Account 46011-30 "Two Wheel BRC - Waldorf - St. Charles TC" is mapped to Fairfax GMU. Its months equal REMS FAIRFAX 2-Wheel fees in Mar, Apr, Jun, Jul and Sep (prog\fees_site.py).

## Build so far, 2026-11-30 (Angie)

- `build\build_2026.py` builds the 2026 rows in Rick's format, as data for the page.
  - Test run (bench data\out_2026_TEST.json): 830 detail rows; classes 497 (2-Wheel 399, 3-Wheel 54, ARC 1, BRC2 15, IME 28); students 4,173.
  - Each month Jan-Oct ties to the PL CSV: class fees + LDW + other = Total PRU Sales, and the cost lines = CSTSLS. Rent Jan-Oct is 147,260.65 (row 78500).
  - File 2 sales add to 1,660,571.02, the Book's figure.
  - Nov-Dec cost of sales and rent are still 0 in the test: they wait on Rick's months.
- `build\build_page.py` takes the job 19 page unchanged and adds a data block `src-2026` (also carried by the page's own save) and a "Download for Rick" button. The button writes both CSVs: 2026 from `src-2026`, 2027 from `planAgg()`.
  - Tested in the browser: tie 2 holds both years.
  - The 2027 totals equal the P&L's own rows: 13 = 2,011,791.21, 16 = 607,445, 72 = 188,995.49.
  - A figure typed by hand on P&L row 13, 16 or 72 stops the export and names the row (tested: typed, then cleared).
- Spelling: the planner's "First Ride" is written `IME` in both years, as REMS and the GL call it.
- 2026 ARC: its cost (66201, $580) sits at Manassas Mall, and its fees are inside 462xx with BRC2. 2027 ARC is planned at site `All`.

## His answers 10-11, Angie's chat, question tool, 2026-11-30: 2026 classes and students after 11/20

He asked (his words): "So i don't have 12 month, this is only what we have up to 11/20, you didnt complete th set with a forecast for Decmber?"

- Q10, typed: "use 2025 December number for a forecast and what we have already booked into rems."
- Q11: "Larger of the two (Recommended)".
  - Nov 21-30 2026 comes from REMS as booked.
  - December 2026, for each class type, takes whichever of these has more classes: the classes booked in REMS sheet `Sergio 2026`, or December 2025 from sheet `Sergio 2025` under job 20's rule.
  - That source's sites and students go with it.
- Counted before he answered (bench prog\pru_dec_counts.py, 2026-11-30):
  - December 2025: 12 classes and 73 students (2-Wheel 9, 3-Wheel 3).
  - December 2026 booked: 11 classes and 62 rows not cancelled (2-Wheel 10, IME 1).
  - Nov 21-30 2026: 10 classes (2-Wheel 8, 3-Wheel 2).

## Forecast built, 2026-11-30 (Angie; bench run between 10:26:59 EST and the page test)

- `build\build_2026.py` now adds the forecast. A booked seat is a row with no status yet, or I-* or COMPLETE; a class counts if it has one.
- Bench run (data\out_2026_TEST2.json, its printout run_2026_TEST2.txt; REMS copy md5 73f114c2 before and after):
  - Nov 21-30 booked: 10 classes, 90 students.
  - December: 2-Wheel booked 10 (Dec 2025: 9) -> booked, 59 students; 3-Wheel booked 0 (Dec 2025: 3) -> Dec 2025, 14 students; IME booked 1 -> booked, 1 student. 14 classes, 74 students.
  - 2026 now: classes 521 (497 + 24), students 4,337 (4,173 + 164).
- Own test (prog\pru_fc_test.py, data\fc_test.txt): every non-forecast row (810) and every Jan-Oct class/student row (318) unchanged; the Nov/Dec added equals the forecast; totals add. Two planted faults (prog\pru_fc_plant.py) each failed it.
- Page `site\job21 TEST2.html` md5 3a01d36a: Download for Rick gives 2026 classes 521, students 4,337, sales 1,660,571.02; 2027 lines and every 2026 money line identical to the earlier page.
- Class-code scan (prog\pru_mask_lines.py): 0 in the outputs, the program, the page and this file.

## 2026 cost of sales and rent by month, all 12 (Rick's message, 2026-11-30; checked by Angie)

- Source: the Book's `02 - 2027 P&L and Balance Sheet Budget.xlsx`, round 11 (`C:\AI_Building\AI_Financials\04 Budget\2027\06 All companies and Consolidated\2026-11-29 r32 round 11 service GP - rick RICK-HOME-dfb37107\`), md5 9f5e0a52567cba99cb0183cbf9127e57, sheet `PRU P&L`, row 126 (Total Cost of Sales) and row 180 (Rent).
- Bench prog\pru_book_rows.py read rows 122, 124, 125, 126 and 180: every month equals Rick's figure, and each year cell (Y) equals its sum. ALL MATCH.
- Jan-Oct tie to the GL sums already counted: sales 1,524,940.58, cost of sales 390,093.29, rent 147,260.65.
- Nov-Dec are Rick's forecast (the 2025 month x Jan-Oct 2026/2025). His claim; not recomputed by Angie.
- Year: cost of sales 421,005.32, rent 165,511.13. These replace the 2026 budget workbook's 427,937.70 and 164,739.64 (Q3's source, replaced by Q8).
- Bench run (data\book_2026.json -> data\out_2026_TEST3.json, printout run_2026_TEST3.txt; REMS copy md5 73f114c2 before and after): 856 detail rows.
- Own test (prog\pru_cr_test.py, data\cr_test.txt), TEST2 vs TEST3: the 850 rows outside Nov-Dec cost/rent/GP are identical; each of the 24 months of cost and rent equals the book file; Nov-Dec gross profit fell by exactly the cost added; the year totals equal the Book. Two planted faults (prog\pru_cr_plant.py) each failed it: a Dec cost +1 (tests 2, 3, 4) and a Jun classes +1 (test 1).
- Page `site\job21 TEST3.html` md5 f0f406d4: Download for Rick gives 2026 cost_of_sale 421,005.32, rent 165,511.13, gross profit 1,201,096.65 (= revenue 1,622,101.97 - cost); classes 521, students 4,337; every 2027 total unchanged (cost 607,445, rent 188,995.49). No console errors. Class-code scan: 0.

## Fresh class data, 2026-11-30 (his upload; his question 14 yes)

- He asked: "do yo have access to this file" (the Google sheet 'Sergio PRU Class Data', owner aearles, changed 2026-11-30 12:11 EST) and said "She added fresh 2026 data". Q14: "Yes, download and rerun (Recommended)". The connector route would have carried the whole workbook, personal columns included, through the chat, so he uploaded the Excel himself.
- Bench copy: data\Sergio PRU Class Data 2026-11-30.xlsx, 4,488,581 bytes, md5 3b6c96821e3ed93f5d5c9a2ae2b7349b (the same before and after the run). It has the same six tabs as the 11/29 copy.
- Same rules (job 20 class rule to 11/20; Q10/Q11 forecast after). Run data\out_2026_TEST4.json, printout run_2026_TEST4.txt.
- Against TEST3 (prog\pru_run_diff.py, data\diff_TEST3_TEST4.txt): 11 rows differ, all Nov-Dec classes or students. Every Jan-Oct row and every money row is unchanged.
  - Nov 1-20: +1 2-Wheel class at Fairfax GMU (8 students) and +1 IME class at Manassas Mall (2 students); a few student counts moved.
  - Nov 21-30 booked: still 10 classes, 88 students (was 90).
  - Dec: 2-Wheel booked 10 classes, 72 students (was 59); 3-Wheel stays Dec 2025, 3 classes and 14 students; IME booked 1 class, 2 students.
  - 2026 now: classes 523 (was 521), students 4,360 (was 4,337).
- Page `site\job21 TEST4.html` md5 0aa03ea086436e8b7d886fcafadfddf4: Download for Rick gives 2026 by month for all 12 months; classes add to 523, students to 4,360; money and every 2027 total unchanged. No console errors. Class-code scan: 0.
