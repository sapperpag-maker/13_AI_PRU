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
