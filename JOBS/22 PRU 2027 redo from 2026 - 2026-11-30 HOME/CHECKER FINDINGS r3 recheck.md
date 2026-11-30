# Blind checker, round 3 re-check: findings, copied word for word from its hand-back (2026-11-30)

The app refuses a checker's own findings file, so Angie copied its report here unchanged. Same checker and bench as round 3: C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job22 blind check r3 - CHECKER-HOME-W30C\.

RE-CHECK, job 22 round 3, repaired piece (CHECKER-HOME-W30C). This is the second check of this piece; 1 earlier failed check (mine, F1). I worked under office-review-adversarially, which I invoked at the start of this job.

VERDICT: PASS. Item 8: REACHES GOAL. F1 is repaired and I found no new finding.

PIECE: job22 TEST5.html, md5 011333f1a3758c9db970196538733c48, 208,594 bytes. Checked at the start and again at the end.

1. DIFF (diff2.py, line by line with line endings kept)
   - Against the accepted page (e1d1cc46): the same 5 spans as before. These are the new J21 function (line 252), the range-row c26/n26 (254), the total c26/n26 (257), the tab note (653) and the download note (705).
   - Against the earlier piece (8297cfaa): only lines 653 and 705 changed, and both changes are note text only.
   - The builder's claim is true.

2. BOTH NOTES AGAINST JOB 21'S RULE (build_2026.py lines 10 and 93-130)
   - Tab note now says: "from the class data (REMS, cancelled classes out; counted to November 20; November 21 to 30 as booked; December, for each class type, as booked or as December 2025, whichever has more classes)".
   - Download note now says: "from the class data (REMS, cancelled classes out): counted to November 20; November 21 to 30 as booked; December, for each class type, as booked or as December 2025, whichever has more classes. This is the base the 2027 plan is built on."
   - Counted through Nov 20: true. The cut-off is 2026-11-20 and only later dates are left out.
   - Nov 21-30 as booked: true.
   - December, the larger by classes for each type: true. On a tie the rule takes the booked figure and the notes don't say so, but no type tied (2-Wheel 10 v 9, 3-Wheel 0 v 3, IME 1 v 0). So no figure is wrong.

3. FIGURES AND RICK FILES
   - check_table.py, rerun on a copy of the repaired piece: 0 mismatches in 11 rows. The rows add to 523 classes and 4,360 students. The planted fault (3-Wheel dropped from the range rows) is still caught, in 8 of 11 rows.
   - Browser run on port 8822, nothing saved; I confirmed the new note text is on the page. Identical by SHA-256 to the accepted page: planAgg, gpBlocks, the 2027 totals (553 classes, 4,589 students, $1,798,241.59), 2026 sales and gross profit, the 12 other download sheets, and both Rick files (detail and byMonth, plus "bad").
   - 2027 Goals download sheet: matches the accepted page except the note row and the 2026 classes and students cells, and those cells equal the JSON.
   - The visible table equals the JSON. No console message.
   - I made an edit (fill 50%), then clicked Reset everything twice. The edit is gone and the table holds. I removed the draft key my test left behind, so the page's local storage is empty again.

4. WHOLE PIECE
   Outside the 5 spans the piece is the same as the accepted page, byte for byte. I read every changed span in full and found nothing else that fails.

FINDINGS: NONE.

RISKS (not defects, unchanged; they do not decide the verdict)
- R1. The notes say "cancelled classes out". Job 21's actual rule is narrower: a class counts only if a student took it (after Nov 20, only if a seat is booked). Testing this needs the class workbook, which I did not open.
- R2. The tab sentence "BRC2, First Ride, ARC and HD are counted under ARC, BRC2, IME and Other" does not match job 21's count, which has no First Ride or HD course at all. Whether 2026 had any such classes: UNRESOLVED.
- R3. The page has no character-set line, so some characters show garbled when served locally. The accepted page does the same.

FILES I WROTE THIS ROUND (on my bench, C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job22 blind check r3 - CHECKER-HOME-W30C\)
- test5b_copy.html: 208,594 bytes, md5 011333f1a3758c9db970196538733c48
- diff2.py: 1,066 bytes, md5 7ab80af3d37ec80f92cbaf3c6c519c6e
- out_diff2.txt: 2,741 bytes, md5 bba0c2ccc91c0ede3b1fe471506b57a4
- check_table.py: 4,608 bytes, md5 6fbc76a9324e29469b0b498ad3550dac. Edited this round so the planted copy can be made from a named file.
- out_check_table_r2.txt: 3,652 bytes, md5 f3a3164616bffdce117830494a1dbd12
- NOTES checker r3 recheck.md: 2,759 bytes, md5 d00d0007806288abf3285ad01bbd34d8. My findings, written before the hand-back.
The first round's files are unchanged: accepted_copy.html e1d1cc46, test5_copy.html 8297cfaa, NOTES checker r3.md 9aad4200, out_check_table.txt 8e3a8190, diff_and_sum.py 0ae1be90, out_diff_and_sum.txt adcdf468, embedded.py 639047c6, planted_J21.js 0f1c7c1b.

WHAT I READ: the piece 011333f1; the accepted page e1d1cc46 (TEST4 in the same folder has the same md5); build_2026.py 75d1d8d9; out_2026_TEST4.json 3e266bdf; GOAL.md fbc08a16 (read in the first round). I opened no check request, checker findings, ACCEPTED, LAWYER, Checkpoints, run_2027, plan_2027 or build_2027.py file. I opened no class workbook or key file and printed no class code.

NOT CHECKED: the published ONE VIEW or artifact copy; the bytes of the downloaded Excel file (I compared the sheet rows, not the file); the goal's tests 1-4, apart from the console; R1 and R2.

MY MISTAKES THIS ROUND: 1. I tried to edit check_table.py before re-reading it; the edit was refused and I re-read it first. 2. One click on a stale screen reference failed after the page redrew; I found the button again and clicked it. Neither touched the piece. The first round's mistakes are listed in my first hand-back.

TOKEN COUNT: UNRESOLVED.
BACKGROUND SHELLS: NONE STARTED. I reused the pru-job22-2027 preview server that was already running.
