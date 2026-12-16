# Job 16 r10: Angie's own tests after the blind check r9 (2026-12-15). Not a verdict; only Sergio accepts.

Page: `job16 31c363c5.html` (263,260 bytes). Program output: `OWN TESTS r10 - program output.txt` (own_tests.py, TEST: PASS, 0 failures).

Repairs, against `CHECKER r9 FINDINGS.md`, after his Q31 "Fix both, go to LAWYER":
- 1: on a 2027 page the header says "2027 to <the file's date>" (trk-meta asof), no longer the last booking week.
- 2: on a 2026-dated file holding 2027 bookings, the 2027 Actual cards say "held back until January's first file"; with no 2027 classes they still say "no 2027 data yet".

Test 13 now also checks: the 2027-dated copy's header reads "2027 to 2027-03-14" and not its booking week 2027-04-11; the Dec copy's cards say held back; today's cards are unchanged.
Not done: the page opened headless only; no tenth blind check (his Q31).
