# Job 28 goal: a COGS tab on the PRU 2027 Planner

Accepted: his question 17, 2026-12-02, "Yes, build it (Recommended)". His question 18, on the coach rule: "Keep the planner's cost (Recommended)". 2027B coach cost stays as the planner computes it. The tab shows 2026's classes over 6 students with one coach and with two beside it.

His words, Angie's chat, 2026-12-02: "I want you to add a tab dedicated to COGS. I want to be able to see coach expenses and range rent and storage costs. current year numbers should match the book and reconcile with the GL (plus the forecast for any missing month." His question 16: "Yes, write the plan (Recommended)".

Built from the live page `C:\AI_Building\AI_PRU\JOBS\27 PRU ARC 2026 is the 11 paid - 2026-12-01 HOME\job27 0d7e6227.html` (accepted, his Q11).

Rick's answers, 2026-12-03 (his claim; to be re-derived): Cost of Sales = coach pay, accounts 66001-66018, 66101-66118, 66201, 66202, 66300, 66400, 66450, 66600 and 67700 LDW cost, all -30. Rent = 78502, 78506, 78508, 78511-78514, 78518, 78521 and 78545 Rent-Other, -30. No storage account. Book 02 round 24, sheet "PRU P&L", rows 124 and 125 (md5 3819079b). Weekly GL `SP #15 AI_P&A GL History Detail Postings WEEKLY.csv` (7a47228e), store PowerU. November and December are forecast.
His question 19: "Schedule detail (Recommended)". Storage shows as a detail line taken from the V3 rent schedule's fees, marked as not a GL account. The rent total stays the Book's.
His question 20: "Show below COGS (Recommended)". QA pay (72210-30), site manager pay (72300-30) and the 72200-30 part of the monthly coach payroll entry show as their own line under COGS. The COGS total stays the Book's.

## What the finished tab shows

1. Cost of goods sold by month, for 2026 and 2027B, in groups: coach expenses, range rent, storage, and any other cost the Book carries in PRU cost of goods sold. The total is the Book's.
2. 2026: closed months come from the GL, account by account. Months the GL does not hold yet come from the Book's forecast. Each month is marked actual or forecast.
3. Detail by range: rent and storage by range and month. Coach cost by range, and by course where a source allows it.
4. Cost per class and per student, by range.
5. A sources line naming each file, with its sheet and accounts.

## The tests that say so

1. Each 2026 actual month: each group equals the sum of its GL accounts (POW, -30) to the cent, recomputed by a program.
2. Each 2026 month: total cost of goods sold equals the Book's PRU cost of goods sold line for that month.
3. Each month: the range detail adds up to its group. Any amount no source places on a range shows as its own "not placed on a range" row, never spread by guess.
4. Every figure on the other tabs equals job27 0d7e6227.html.
5. 2027B: each group equals the cost the planner already computes. Nothing moves unless he says so.

## Open, before building

- Rick's account map: which GL accounts make each Book line. Asked through Piston, 2026-12-02.
- The coach rule. His claim, 2026-12-02: "every class with more than 6 students needs 2 instructors". The class data does not bear this out as written (see PLAN.md). His word is needed on what the 2027B coach cost assumes.
