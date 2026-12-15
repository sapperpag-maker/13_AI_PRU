# Job 16 r1: Angie's own tests (2026-12-15). Not a verdict; only Sergio accepts.

Page: `job16 f8496bbe.html` (216,328 bytes), built by the bench's build_tracker.py from:
- the live planner `job28 9ec5d706.html` (its style sheet; its figures read through its own test hook into plan27.json);
- Sergio PRU Class Data 12-15.xlsx, md5 965d81ad (tracker_count.py into actuals.json; coach_count.py into coach_new.json);
- app.js, the tracker's code.

Program output: `OWN TESTS r1 - program output.txt` (own_tests.py, TEST: PASS, 0 failures).

1. Tabs: Students and Classes, Prices, 2027 Goals, Cost of goods sold, Coaches (his Q13). Range tabs: the planner's 13 less the three he left out (his Q17), in the planner's order.
2. 2027B: 273 figures equal the planner's own (classes, students and cost by range; sales and GP by range and month; totals with LDW and other parts: $1,716,625 sales, $1,123,438 GP, 544 classes, 4,569 students).
3. 2026 Actual: 1,476 cells equal a fresh count by a second program (coach_count.py's Demand Analysis rows, its own course and site maps). 2026: 4,350 students, $1,579,732, 520 classes.
4. 2027 Actual is blank with no 2027 data. One planted 2027 class (Fairfax, 2-Wheel, March) moves its own class, its range and the totals only (198 series checked); its cost is one class at Fairfax's 2027B cost per class ($1,482.40).
5. Gross margin = GP / sales in all 33 range and column cells.
6. Coaches: with a year picked, each year's rows, tested and pass rate equal a fresh sum (2024 5,120 rows, pass 91.3%; 2025 4,670, 91.3%; 2026 4,658, 91.4%, to week 50); compared, weeks 1 to 50 of each year.

The rebuilt coach count (coach_count.py = job 15's 16d75431 plus job 17's cancelled-class rules) gives the live dashboard's data block exactly when run on job 17's file 281b2239 (same_as_live.py: RESULT: SAME).

Planted: one 2026 figure moved by 1 on the page dump: own_tests.py TEST: FAIL (26 failures).

Seen, not a fault: ARC and Other, 2026 Actual: $1,393 class fees against the planner's $7,430 of 2026 cost, so GP -$6,037 (-433.4%). Where the planner's ARC and Other 2026 sales came from the Manual Log ($22,751), the class data holds only $1,393 of ARC fees.
Not done: the page was opened headless only (screenshots of three tabs read); not in the Browser pane.
