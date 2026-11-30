# Blind checker, round 3: findings, copied word for word from its hand-back (2026-11-30)

The app refuses a checker's own findings file, so Angie copied its report here unchanged. Its programs are in C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job22 blind check r3 - CHECKER-HOME-W30C\. Page checked: job22 TEST5.html md5 8297cfaac094fafb417126b7be31e2b2 (superseded by the F1 repair, md5 011333f1).

BLIND CHECK r3, job 22 item 8 (CHECKER-HOME-W30C). I invoked office-review-adversarially first, before reading anything. I also asked the rules program (as helper, "before checking", review/budget).

VERDICT: FAIL, 1 finding. Item 8: DOES NOT REACH GOAL. The figures all reach the goal. The fault is in the download sheet's note.

PIECE: job22 TEST5.html. md5 8297cfaac094fafb417126b7be31e2b2, 208,435 bytes. Checked before I started and again at the end.

WHAT I CHECKED
1. Program check, check_table.py. It sums out_2026_TEST4.json for each "Results by range" row and compares with the page.
   - I took the range-to-site map from the page's own sheet names and checked it against the J21 map S.
   - All 9 JSON sites fall into a row.
   - Result: 0 mismatches in 11 rows. Total is 523 classes and 4,360 students, and the rows add to that.
   - The page's embedded src-2026 detail equals the JSON's detail (860 rows).
2. Diff of the accepted page against TEST5, line by line with line endings kept. There are exactly 5 changes:
   - a new function J21 (line 252)
   - the range rows' c26/n26 (line 254)
   - the total's c26/n26 (line 257)
   - the tab note (line 653)
   - the 2027 Goals download note row (line 705)
   Nothing else changed. The other uses of c26/n26 in the page are unrelated local variables.
3. Browser run, port 8822, nothing saved (localStorage empty).
   - Comparison page: job22 TEST4.html in the same folder. Its md5 is e1d1cc46, the same as the accepted page.
   - Identical by SHA-256 between the two pages: planAgg, gpBlocks, the 2027 fields of goalsCompare, 2026 sales and GP, 12 of the 13 plannerSheets, and rickFiles detail, byMonth and bad.
   - 2027 Goals sheet: one note row was added. The 11 table rows are identical except the Classes 2026 and Students 2026 cells, and every row after them is identical.
   - The visible table equals the JSON. No console message of any kind.
   - Reset everything: I made an edit, then clicked Reset twice (the button arms on the first click). The table holds, with 523 / 553 / 4,360 / 4,589 and sales of $1,798,241.59.
4. Planted fault: in a copy of J21 I dropped 3-Wheel from the range rows. The check flags 8 of 11 rows as MISMATCH, so it catches the fault. The Total row alone does not catch it.

FINDINGS
F1. The "2027 Goals" download sheet, row 4, reads: "2026 classes and students are counted from the class data (REMS, cancelled classes out), the base the 2027 plan is built on." Job 21's rule (build_2026.py lines 96-130) is not all counted actuals:
   - Nov 21-30 is booked seats: 10 classes, 88 students (JSON forecast.nov_booked).
   - December is a forecast for each type: 14 classes, 88 students. Of these, 3-Wheel is 3 classes and 14 students taken from December 2025.
   So 24 of the 523 classes and 176 of the 4,360 students are booked or forecast, not counted. The download note says "counted" and leaves this out. The tab note states it correctly.

RISKS (not defects, do not decide the verdict)
R1. Both notes say "cancelled classes out". Job 21 actually keeps a class only if a student has status I-... or COMPLETE (after Nov 20: a booked seat). A class with only no-shows is also left out. I could not test whether such classes exist, because I did not open the class workbook (privacy).
R2. The unchanged tab sentence "BRC2, First Ride, ARC and HD are counted under ARC, BRC2, IME and Other" no longer fits the 2026 class columns. In job 21's count that row is ARC 1, BRC2 15 and IME 30 classes; job 21's course list has no First Ride or HD. Whether 2026 had any First Ride or HD classes: UNRESOLVED.
R3. The page has no meta charset. Served from http.server it decodes as windows-1252 and dashes show as garbled characters. The accepted page does the same. Outside item 8.

FILES I WROTE (all on my bench, C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job22 blind check r3 - CHECKER-HOME-W30C\)
- accepted_copy.html: 207,444 bytes, md5 e1d1cc463629bcee322aa91ce07d5157
- test5_copy.html: 208,435 bytes, md5 8297cfaac094fafb417126b7be31e2b2
- diff_and_sum.py: 1,475 bytes, md5 0ae1be904c6af3c0bb456dcc86a79eee
- out_diff_and_sum.txt: 7,663 bytes, md5 adcdf468b994fc44ef8170c202806a54
- embedded.py: 872 bytes, md5 639047c6c5664ec3d8f015aee64ea559
- check_table.py: 4,474 bytes, md5 e7233ae6933c3ff90c255fecebbe7bc5
- out_check_table.txt: 3,611 bytes, md5 8e3a8190bc26fc0dc96c78e1a9abb29b
- planted_J21.js: 601 bytes, md5 0f1c7c1bfe2613d7a4e934edde53662f
- NOTES checker r3.md (my findings, written before any builder claim): 3,137 bytes, md5 9aad4200c52616df1139e8f3bf0ec005

WHAT I READ
- GOAL.md: md5 fbc08a16b0dfbac7f7235f6a82f7c901 (it shows as modified in git)
- build_2026.py, lines 1-139: md5 75d1d8d97a9c74e6d9628db68b2f7606
- out_2026_TEST4.json: md5 3e266bdf61e4a15cba149bd26d6bfe0b
- TEST5 and the accepted page (md5s above)
- launch.json, and the site folder listing with md5s
I opened no check request, checker findings, ACCEPTED.md, LAWYER or Checkpoints file, run_2027 file, plan_2027 file or build_2027.py. I opened no class workbook or key file, and printed no class code.

NOT CHECKED
- The page as published through ONE VIEW or an artifact. I only ran it on the local server.
- The xlsx bytes of the download (xlsxBytes). I compared the plannerSheets rows, not the file.
- Tests 1-4 of the goal, apart from no console error. I ran no class-code scan, but the diff added only code and note text.
- R1 and R2, which need the class workbook.

MY MISTAKES
1. I called setTab("goals") with a wrong id. It threw an error in my console call and stopped that view from drawing until I reloaded. The page was not at fault and no file changed.
2. On the first Reset I clicked once, not knowing the button needs a second click. I found this from the source and redid the test properly.
3. My edit test left a localStorage draft key on the 127.0.0.1:8822 origin. I removed it, and localStorage is empty again.
4. The rules program refused my first two asks because of wrong flags. The third ask was served.

TOKEN COUNT: UNRESOLVED.
BACKGROUND SHELLS: NONE STARTED. I reused the already running pru-job22-2027 preview server and started no process.
