# Job 16 r2: Angie's own tests after the blind check r1 (2026-12-15). Not a verdict; only Sergio accepts.

Page: `job16 388b434b.html` (219,202 bytes). Program output: `OWN TESTS r2 - program output.txt` (own_tests.py, TEST: PASS, 0 failures).

Repairs, against `CHECKER r1 FINDINGS.md`:
- 1 to 4: his Q18 "Tracker layout, change the goal (Recommended)"; test 1 rewritten in GOAL.md.
- 5: title and heading read "PRU business tracker".
- 6: the 2027 Goals tab adds "Loss Damage Waiver and other parts" and "Total with Loss Damage Waiver and other parts" (2027B $1,716,625 sales, $1,123,438 GP, 65.4%, as on the planner); the actual columns show a dash there.
- 3 (order): 2027 Goals lists Total first, then the planner's range order.
- 7: ARC and Other 2026 cost, GP and margin carry a * and a note saying they do not compare.
- 8: each class counts in the month of its first day (tracker_count.py; 17 classes of 2026 moved month; 2026 totals unchanged: 4,350 students, $1,579,732, 520 classes).
- 9 and 11: his Q19 "Include bookings": months after the file's last week (2026-12-13) are marked "(bookings)", the month in progress "(held and booked)", with a note.
- 10: his Q20 "Full year always": the page opens on the full year; the planted 2027 class no longer changes what opens.
- 12: the note says the page holds no 2027 books yet and uses the 2027B rate for every month; a warning names any range with 2027 classes and no 2027B rate.

Tests: as r1, with test 3 now a fresh count straight from the workbook's 2025 and 2026 Demand Analysis sheets by first class day (1,476 cells), and a new test 7 on the 2027 Goals table as drawn (row order, the LDW total, the * and its note, the title, the bookings note).
Not done: the page was opened headless only.
