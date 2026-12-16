# Own tests, LAWYER round 2 repair - job16 3ac9b54a.html

Built 2026-12-16 by Angie (second account, ANGIE-HOME-a68be4b0) on his Q34 "All 9 points (Recommended)", Q35 "Rounding note (Recommended)", Q36 "Label it 'average paid' (Recommended)", Q37 "Trim to what tabs show (Recommended)".
Bench: C:\AI_Building\AI_MISC\06 Benches\2026-12-16 PRU job 16 round 2 - ANGIE-HOME-a68be4b0\ (the round 1 bench is untouched; the accept record of 31c363c5 names files there).
Not a verdict: whoever builds never judges.

## Inputs, the same as the accepted page's
- Sergio PRU Class Data 12-15.xlsx 965d81ad; actuals.json a77de5d8 (tracker_count.py r2 on the same workbook writes the same bytes, a77de5d8); plan27.json fc387fd4; coach_new.json fe29eadd; job28 9ec5d706.html.
- Baseline: the r1 programs on this bench rebuild 31c363c5 byte for byte.
- Build: `python3.14 -B -I build_tracker.py "job28 9ec5d706.html" actuals.json plan27.json coach_new.json app.js tracker_r2.html 2026-12-16 2026-12-13` -> 154,639 bytes, md5 3ac9b54a86e02731f2332e467b24026d.

## What changed, point by point
1. F2: the planner's rounding note on the four figure tabs (his Q35).
2. F3: Cost of goods sold month table gains "2027 Actual vs 2026 Actual", in every row and total (app.js renderCOGS).
3. F4: course codes behind each class named in the sources note.
4. F5 (his Q37): trk-data carries 2026 and 2027 only; dash-data carries only the Coaches tab's student rows, merged on year, week and coach (site and course dropped: 1,604 rows to 1,473, every count's total unchanged), and its two notes' counts. The class rows (dem), zone, empty and cancelled lists are gone. The 2026 class-day rows stay: they feed the year-to-date figures once 2027 has data.
5. F6: viewport tag `width=device-width,initial-scale=1`, as job 17.
6. F7 (his Q36): Prices card "Average price paid per student (not the list price)"; the note says these are not list prices.
7. F1, second verdict: tracker_count.py keeps the last week by the class's year, not the sheet's.
8. First verdict F1: the margin card's 2027 Actual line gives its reason, as the other cards.
9. Halves round away from zero, as on the planner: $572,715.50 prints $572,716.

## Results
- own_tests.py, tests 1-13: TEST: PASS, 0 failures (OWN TESTS LAWYER r2 - program output.txt). One test line changed: T10's card name now reads "Average price paid per student, all ranges, full year" (point 6).
- r2_tests.py, points 1-9: TEST: PASS, 0 failures (OWN TESTS LAWYER r2 - round 2 points output.txt). Checked at 375 px.
- The same r2_tests.py on the live page 31c363c5: FAILs at points 1-4 and stops at point 4 (bench r2_tests_on_old_page.txt). Point 7 on the r1 tracker_count.py: a synthetic sheet "2026 Demand Analysis" with a 2026 and a 2027 class gives 2026 -> 2027-06-13 (old) against 2026-12-20 (new).
- Not tested: a real phone, the page inside ONE VIEW.
