# Job 28 plan: the COGS tab (DRAFT, for his yes)

Goal: `GOAL.md` in this folder.

## Sources, and what each can add

| Source | What it gives the tab | What it cannot give |
|---|---|---|
| GL, `C:\AI_Building\AI_Financials\00 Raw data\GL\2026 YTD 101E GL History Detail Postings - All Accounts.csv` | 2026 cost by account by month (cost of sales posts once a month) | coach pay by coach or class; account names (needs Rick's map) |
| The Book (Rick) | the 2026 PRU cost of goods sold lines, actual plus forecast | detail below its lines |
| REMS class data, `C:\AI_Building\AI_PRU\JOBS\17 PRU cancelled classes out - 2026-11-26 HOME\Sergio PRU Class Data.xlsx` | each class: range, course, date, students, fees, seats, and the coaches named on its students (three Instructor columns) | pay amounts |
| V3 log, sheet 26 Rent Schedule (md5 37c427cf) | each range's weekend and weekday rate, storage (e.g. Manassas Mall $650), and the weekends booked in 2026 | coach cost |
| V3 log, sheets Master and Parameters | bookings by range; site codes to range names | coach or cost (survey A, job 03) |

## Steps

1. Get Rick's account map and the Book's 2026 monthly lines, with md5.
2. One program groups the GL accounts into coach, rent, storage and other, by month. It ties each month to the Book.
3. Range detail: rent and storage from GL accounts by range where they exist; otherwise from the rent schedule's rates times the weekends REMS shows held, with the rest in "not placed on a range". Coach cost by range: from GL accounts by site where they exist; coach-days from REMS give the split by course.
4. Build the tab from job27 0d7e6227.html by exact swaps; my own tests 1 to 5.
5. A blind checker, then LAWYER, then his yes, then the Brain puts it live and Rick gets the export.

## Progress, 2026-12-03

Step 1 done: Rick's answers are recorded in GOAL.md.
Step 2 done: my own program, `C:\AI_Building\AI_MISC\06 Benches\2026-12-03 PRU job 28 COGS tab - ANGIE-HOME-6ee23baf\gl_cogs.py`, read the weekly GL (md5 7a47228e, store PowerU, -30 accounts) and matched Rick's figures to the cent:
- Cost of sales: coach $383,404.75 plus LDW cost $6,688.54, Jan-Oct $390,093.29.
- Rent: Jan-Oct $147,260.65. November $11,614.95 and December $6,232.95 are already posted.
- Coach-related pay posted in the 10 monthly coach pay entries: QA (72210) $12,000.00, site manager (72300) $19,780.00, and 72200 $7,297.50, a total of $39,077.50.
Step 3 done: each cost account's range is in its own name in Rick's account map (PL PRU 10-26.csv); all 53 accounts tie to its October YTD. Storage is the V3 schedule's fees, as a memo. Coaches named by range from the class data.
Step 4 done: `job28 2b3e6d04.html`, built by `build_j28.py`; my own tests 1 to 5 pass (`OWN TESTS r1.md`).
Next: step 5, the blind checker.

## The coach claim, checked 2026-12-02

Source: the class data above, sheets Sergio 2024, 2025 and 2026. A class is one Class Code, First Date and Site. Students are rows with status I-... or COMPLETE. A coach is a different name in the three Instructor columns, ending (I, I2) dropped. No name was printed.

| Year | Classes over 6 students | 1 coach named | 2 or more |
|---|---|---|---|
| 2024 | 430 | 207 | 209 (14 with none) |
| 2025 | 365 | 149 | 216 |
| 2026 | 416 | 183 | 231 (2 with none) |

In 2026, 173 of the 183 single-coach classes had 7 or 8 students; 10 had 9 to 12. Most were BRCE (133) and BRCEM (38).
Limit: the sheet names the coach who signed each student, so a second coach who signed no one would not show. The GL cannot settle it, because it holds no pay by class.
