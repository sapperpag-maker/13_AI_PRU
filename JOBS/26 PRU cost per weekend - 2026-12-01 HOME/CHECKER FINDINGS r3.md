# Job 26 - blind checker r3, hand-back as received (2026-12-01)

Angie files the checker's hand-back from the session's record; a helper writes no report file. Checker ANGIE-HOME-W30b-C26R3, Opus; bench `C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 blind check r3 - ANGIE-HOME-W30b-C26R3\` (PROGRESS.md md5 176B015648BA8770814450D3BBD7ED2A).

Piece: job26 58127731.html, md5 58127731093f38b4fada6ca0209b4fdf. Goal md5 f409318f154bb351d63c1ac02c0bee04.

**FAIL**, 2 findings, both words on the page; every figure it re-derived was right. Failed checks on job 26: 2 (r1, r3). Put to Sergio under R-1916: Q78 "Rebuild once, then check (Recommended)".

## Findings, and what was done
1. Items 1, 2, test 8: a note still says "Loss Damage Waiver, other parts and range aid ... carry no 2026 cost", while the block is now "Loss Damage Waiver and other parts" and the 2026 aides sit in the ranges' cost. Done in round 4: the three places renamed; the note says a range's 2026 cost holds its range aides.
2. Item 6: the note says 2026 gross profit is "its sales less Cost of Sales less Rent", while the page also takes off the $30,750 of aides. Done in round 4: the note says "less Cost of Sales, Rent and the range aides (moved from Salaries, his Q72)".

## Passed, as received
Tests 1, 2 (Stafford +2 classes: sales +7,635.86, cost 0), 3 (Stafford +1 weekend: +2,447.02), 4 (63.9% against 62.8%), 5 (only rows 16, 17, 18, 20, 33, 38, 72, 78, 80 differ from the book, each by the rent and/or aides; Operating Profit 305,547.55), 7 (no console message, 0 odd characters, 0 codes), 8 (aides 30,750; Salaries 276,233.76 and 290,045.45); 268 weekends re-counted. Planted faults A (aides by classes), B (Salaries not reduced), C (coaches by classes): all caught.

## Risks, as received
1. Rick's files carry the aides in cost of sale but say nothing about Salaries: if his row 33 stays 322,332.95, the aides count twice in his book.
2. Bad Debts, row 55, is Rick's typed figure, not his 2026 share. Unchanged since r2.
3. Row 326 is read as the 2026 aides actual; not checked against the GL.
4. Aides enter 2027 cost with no raise while Salaries drop by the raised amount: +$1,537.50 of profit.
5. Dead code (RA_CLASSES) and a stale code comment.

## Its mistakes, as received
Staff first names from book labels outside rows 318-330 printed to its tool output (no file); planted copies written by a Python script, not Write; a file:// preview opened in place of its tab.
