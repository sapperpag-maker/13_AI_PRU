# Job 21 goal: the PRU planner holds everything Rick needs

His words, Angie's chat, 2026-11-29: "I want the goal planner file to have everything Rick needs. In this way I can have a circular check that make sure budget, Gl and Books tie to each other."
His words as Rick relayed them, 2026-11-29: "ask her to provide you PRU in a specific format, i want her to add this step to her skill" and "if the file you need is teh planner, then the planner needs everything you need."
The format: C:\AI_Building\AI_Financials\04 Budget\2027\04 PowerRide University\PRU FOR RICK - the format.md (Rick's file, read 2026-11-29).

## What the finished piece shows

1. The PRU 2027 Planner page, built from the live job 19 page (47bbdafc), holds 2026 and 2027 by type, site and month for classes, students, revenue, cost_of_sale, gross_profit and rent, plus class fees, LDW, other and sales by month.
2. One button on the page writes Rick's two CSV files exactly as the format says. Nothing is built by hand on the side.
3. A notes.md is written with each round: each year's sources and the four ties with their totals.
4. A step in a PRU skill (made through create-a-skill, your yes to its workflow PDF first) says what to produce for Rick and how to check it.

## The tests that say so

1. The page's export, read by a program, has the exact headers, types and site names of the format (tie 4).
2. 2026 classes by type equal the course summary (tie 1); any gap is named in notes.md, never forced.
3. For every year and month, revenue over types and sites = class_fees (tie 2); every gross_profit = revenue - cost_of_sale (tie 3).
4. Every 2027 figure the live page shows today is unchanged.
5. The 2026 figures tie to the GL lines of the Book's PRU pages (the circular check), each gap named.
