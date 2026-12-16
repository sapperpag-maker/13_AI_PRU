# Job 16 r5: Angie's own tests after the blind check r4 (2026-12-15). Not a verdict; only Sergio accepts.

Page: `job16 a3c54651.html` (260,969 bytes). Program output: `OWN TESTS r5 - program output.txt` (own_tests.py, TEST: PASS, 0 failures).

Repairs, against `CHECKER r4 FINDINGS.md`, after his Q26 "One basis: year to date (Recommended)":
- 1: every 2026 cell of the Cost of goods sold month table, and its year-to-date cell, carries *.
- 2: the 2027 Goals note's 2026 cost uses the same figure as the table (val), so it reads the year to date once 2027 has data.
- 3, 4: once 2027 has data the Months box is hidden; the Year lines are gone from the tables; a full-year card per tab gives the 2027B goal, 2026, and 2027 Actual held and booked so far, not compared.
- 5: a count cut by days shows one decimal (e.g. 2027B 448.2 students to Mar 14).
- The checker's two small points: the notes start with a capital ("Year to date, to Mar 14."), and the stray fragment is gone.

Test 10 now checks, on the planted copy: no Year line in the month table, the full-year card's figures (2027B goal 4,569 · 2026 4,350 · 2027 held and booked 10), and, on today's page, that the Year line is still there.
Not done: the page opened headless only.
