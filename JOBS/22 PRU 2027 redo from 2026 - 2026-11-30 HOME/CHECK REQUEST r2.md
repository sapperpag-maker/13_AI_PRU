# CHECK REQUEST for LAWYER: job 22 round 2 (Angie, 2026-11-30)

Round 1: FAIL, F1 (students per class cut to 4 decimals). Verdict C:\AI_Building\AI_LAWYER\Office desk\Verdicts\2026-11-30 Angie PRU job 22 2027 redo round 1 - 2839a70f.md.
His answer, Angie's chat, Q21, question tool: "no decimals allowed on students and classes".

Repair: GOAL.md item 3 rewritten on his Q21. prog\build_2027.py now sets each range, type and month's 2027 students = 2026 students per class x 2027 classes, rounded half up to a whole student, and stores students per class as that whole number / 2027 classes, unrounded. Nothing else changed in the program.

Piece: C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU 2027 redo - ANGIE-HOME-W30\site\job22 TEST4.html, 207,444 bytes, md5 e1d1cc463629bcee322aa91ce07d5157. Run log data\run_2027_TEST4.txt; plan data\plan_2027_TEST4.json.
Bench server: launch config pru-job22-2027 (port 8822), http://localhost:8822/job22%20TEST4.html.

Builder's own browser test (not a verdict): 2027 classes 553 and students 4,589, every range-type-month figure whole (0 not whole); Summary Sales $1,798,241.59 = Download for Rick 2027 sales; coach cost $525,705; rent $172,332.44; gross profit $1,100,204.15; 2026 rows hash-identical to job 21; no console error; class-code scan 0.

Privacy as round 1: class data workbook, only Class Code, Course Code, First Date, Site, Status; no class code written anywhere.
