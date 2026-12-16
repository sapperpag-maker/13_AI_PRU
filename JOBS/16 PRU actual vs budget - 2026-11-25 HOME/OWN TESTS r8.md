# Job 16 r8: Angie's own tests after the blind check r7 (2026-12-15). Not a verdict; only Sergio accepts.

Page: `job16 25628628.html` (262,863 bytes). Program output: `OWN TESTS r8 - program output.txt` (own_tests.py, TEST: PASS, 0 failures).

Repair, against `CHECKER r7 FINDINGS.md`, after his Q29 "Blank until January (Recommended)": 2027 Actual switches on only when the file's date (trk-meta asof) is in 2027; a 2026-dated file that holds 2027 bookings shows 2027 Actual blank.

New test 12: the planted data (two 2027 classes, one a booking) built with the file's date 2026-12-13: last 2027 month -1, no year to date, every 2027 Actual cell blank, no 2027 marks, and every series equal to today's page.
Not done: the page opened headless only.
