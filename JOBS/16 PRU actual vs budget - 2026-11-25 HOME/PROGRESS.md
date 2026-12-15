# PROGRESS - job 16, the PRU business tracker (ANGIE-HOME-8da50e18)

Bench: C:\AI_Building\AI_MISC\06 Benches\2026-12-15 PRU business tracker job 16 - ANGIE-HOME-8da50e18

- 2026-12-15 12:38:40 - goal and plan written and sent; his Q9 yes; job 30 dropped by his later words; goal revised (pru-dashboard becomes "PRU business tracker", Coaches tab kept with a year filter); his Q12 yes; Q13 four tabs; Q14 Class Data everywhere.
- 2026-12-15 13:07:45 - bench made; copied in: job28 9ec5d706.html (the live planner), job17 0fcfb06e.html (the live dashboard), Sergio PRU Class Data 12-15.xlsx (md5 965d81ad, 4,470,559 bytes).

## What was found

- Job 17's last count script (pru15_count.py c8f43289, cancelled classes out) is gone: its bench was emptied 2026-12-01. Only job 15's 16d75431 is on disk (bench W25). The cancelled-class rule is rebuilt from job 17's GOAL.md and checked against the live page 0fcfb06e's figures.
- The class data file 12-15, sheets "<year> Demand Analysis": 2024 654 class rows, last week ending 2024-12-22; 2025 739, 2025-12-21; 2026 578, 2026-12-20 (classes booked ahead count; cancelled ones go out by job 17's rule). Counted by cd_vals.py (scratchpad).
- 2027B is read from the planner page itself, run headless through its own test hook (window.__PRU_TEST__: planAgg, goalsCompare). Its default plan totals: sales $1,716,625, GP $1,123,438, 544 classes, 4,569 students. This is the plan built into the page (his plan, job 14). A plan saved later on ONE VIEW is not in the file and is not seen.

## The build, as designed

- Course to class: BRCE, BRCEM, BRCES, BRCR, BRCSA = 2-Wheel; 3WBRE, 3WBRM = 3-Wheel; BRC2W, BRC2P, BRC2M = BRC2; IME = First Ride; ARC = ARC (Rick's map, pru_gp_rebuild.py line 51; BRC2M added). REPLC, SKRT, BRMHD = Other.
- Site to range: the goal check's map (pru_goal_classes.py lines 20-30). 2-Wheel, 3-Wheel, BRC2 and First Ride stand at their range; ARC and Other stand at "ARC and Other", as on the planner (J21R).
- Students, sales $ (Fees) and classes by month (week-ending date), range and class: from Demand Analysis, cancelled classes out, their fees kept (job 17).
- Cost: 2026 Actual cost is the planner's 2026 cost by range (COGS tab, the books). 2027 Actual cost is the 2027B cost per class by range times the actual classes, until the books close each month. GP $ = sales less cost; GP % = GP / sales.
- His answers 2026-12-15: Q15 "Books for 2026, rates for 2027 (Recommended)" (the cost line above); Q16 "'Other' under ARC and Other (Recommended)" (REPLC, SKRT, BRMHD).
- Tabs: Students and Classes, Prices (sales / students), 2027 Goals (sales, cost, GP $ and %, classes, students by range), Cost of goods sold, Coaches (job 17's tab, plus a year filter). Read-only.
