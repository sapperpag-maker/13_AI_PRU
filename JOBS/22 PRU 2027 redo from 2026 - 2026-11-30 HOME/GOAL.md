# GOAL - job 22: PRU 2027 redone from 2026 as counted

His words, Angie's chat, 2026-11-30: "we went overboard with 2027"; "ok do it. maximum priority i need this job done in the next hour. ONE view can be updated last when im done with changes"; "then most of the additional classes should come from Clarckburg and Virginia Beach". Question tool: Q15 "2026 as counted, + growth (Recommended)", Q16 "+5% (Recommended)", Q17 "Keep your plan's prices (Recommended)", Q18 "All 26 to Clarksburg and VB (Recommended)". Mid-build: "in your plan, make sure you account for holiday weekends. We did this already. One new thing, Thank giving weekend we are closed." Q20 "Both (Recommended)": the 2 classes 2026 ran on Thanksgiving Saturday come out of November, and each range's January, July and August classes are scaled by 2027's open weekends over 2026's; total 553, not 549.

## What the finished page shows

1. Opened with nothing saved, the planner's 2027 plan is 2026 as counted in job 21 (the TEST4 run on his class data of 2026-11-30): each range, class type and month has its 2026 classes.
2. On top, 26 more 2-Wheel classes (5% of 523): 13 at Clarksburg and 13 at Virginia Beach, spread over each range's months in proportion to its 2026 2-Wheel classes. 2027 = 549 classes before holidays.
2b. Holiday weekends (Q20): open weekends by month, each Saturday-Sunday in its Saturday's month, with the weekends of New Year, Memorial Day, July 4, Labor Day and Christmas out as in `C:\AI_Building\AI_PRU\.claude\skills\pru-planner-check\pru_goal_classes.py`, and Thanksgiving weekend always out (new). 2026: 5,4,4,4,4,4,3,5,3,5,3,3; 2027: 4,4,4,4,4,4,4,4,3,5,3,3. Each range, type and month = (2026 + extras) x 2027 weekends / 2026 weekends, rounded half up; then the 2 classes 2026 ran on Thanksgiving Saturday (Manassas Mall 2-Wheel, Newport News 2-Wheel) out of November. 2027 = 553 classes: 4,22,63,61,82,63,71,49,51,46,26,15.
3. Students, each range, type and month, = 2026's students per class (students / classes) x 2027 classes, rounded half up to a whole student; the page stores students per class as that whole number / 2027 classes, unrounded. His Q21, after LAWYER round 1 (F1, students per class cut to 4 decimals): "no decimals allowed on students and classes". Every 2027 student and class figure by range, type and month is a whole number. Months with no 2027 class have no students.
4. Prices are the planner's 2027 prices, unchanged (2-Wheel and 3-Wheel $389).
5. Reset everything goes back to this plan. Every 2026 figure is unchanged from job 21.
6. Download for Rick gives the new 2027 by month, with both files' 2027 totals equal to the page's P&L.
7. ONE VIEW is updated last, when he says he is done with changes.
8. The 2027 Goals tab, Results by range, and its download sheet show 2026 classes and students as counted in job 21, the base the plan is built on: Total 523 classes and 4,360 students; each range row = that range's 2-Wheel and 3-Wheel; the ARC, BRC2, IME and Other row = the rest. A note says where they come from. 2026 sales and every 2027 figure unchanged. His Q24, 2026-11-30, after asking why classes went from 566 to 553: "Table uses job 21 count (Recommended)".

## The tests that say it shows it

1. The build program prints 2026 classes 523 and 2027 classes 553, and lists every 2026 range and type with no planner row (none expected, or each named).
2. In the browser, with nothing saved: the 2027 classes by range and month equal 2026's plus the Clarksburg and Virginia Beach 2-Wheel extras, then the holiday rule of 2b; total 553.
3. Download for Rick: every 2026 row identical to job 21's TEST4 page; 2027 classes 553; 2027 sales = the P&L's Total Sales.
4. No console error; class-code scan 0.
5. Item 8: each range row's 2026 classes and students, summed again from job 21's out_2026_TEST4.json, equal the table's; rows add to 523 and 4,360; outside the table's 2026 classes and students, its note and the download's note, the page and both Rick files are unchanged from the accepted page (md5 e1d1cc46).
