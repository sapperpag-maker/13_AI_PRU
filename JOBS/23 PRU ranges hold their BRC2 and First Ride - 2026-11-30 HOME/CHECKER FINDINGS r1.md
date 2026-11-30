# CHECKER FINDINGS r1 - job 23, blind check of job23 TEST2.html (2026-11-30)

The checker was a job agent launched by Angie (ANGIE-HOME-W30b) under R-1875. It was given GOAL.md, the page, the base page and the sources, and the blind clause. The app refused its Write call ("Subagents should return findings as text, not write report files"), so it handed its findings back as text. Angie filed them here, cut only where marked [...]. Its scripts and outputs are in C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 23 blind check r2 - ANGIE-HOME-W30b-C\.

## Its verdict, as handed back

VERDICT: PASS. No failing finding against GOAL.md items 1-7 and tests 1-8.

- It invoked office-review-adversarially at 2026-11-30 17:31 EST, before reading anything, then asked the rules program with --moment "before checking".
- Checked: job23 TEST2.html, md5 81968273A5ED1E85F02F4CA7D9B84BD6. Base: job22 011333f1.html, md5 011333F1A3758C9DB970196538733C48 (the served base.html has the same md5).
- Method: the page run at localhost:8823 through window.__PRU_TEST__, with the base beside it. Expected figures re-derived by its own scripts from REMS (out_2026_TEST4.json) and the Manual Log's Master sheet (Site, Course, Class Date, Total Fee).

Findings: none.

1. Test 1: Results by range 2026 = REMS on every row (Manassas Mall 87/845, Woodbridge 72/663, Fairfax 32/336, Manassas GMU 40/286, Colonial Heights 48/490, Stafford 30/262, Newport News 93/618, Virginia Beach 64/443, Clarksburg 56/412, ARC and Other 1/5); rows add to 523 / 4,360.
2. Test 2: 2027 classes by range = PLAN0 unitMonths by site: 87, 74, 33, 40, 48, 30, 92, 78, 70, + ARC 1 = 553.
3. Test 3: P&L by range rebuilt from the page's own units; every range within 3e-11; rows add to totals within 3e-10.
4. Test 4: P&L, 2027 Goals total row, 2025 and 2027 trend totals, 2026 sales totals identical to the base; both Download for Rick strings identical (83,611 and 1,379 characters); PLAN0 line unchanged; no console errors; class-code scan 0 of 1,813 in page and base, scan proven on a planted code.
5. Test 5: planted fault (Manassas Mall's BRC2 on the other row) caught: Manassas Mall 79/765 not 87/845; ARC and Other 9/85 not 1/5; ARC and Other 2026 BRC2 sales $23,971 not $0.
6. Test 6: 341 views and all 13 Download my edits sheets scanned; 0 hits for "IME", "(IME)", "First Start", "BRC2, IME"; "Start" only in "Start value" and "Start fill %".
7. Test 7: each range's 2026 BRC2 and First Ride classes and students = REMS by month; ARC and Other 0 in 2026; its 2025 kept and = base (BRC2 114 / $31,899; First Ride 7 / $495); the note present.
8. Test 8: each range's 2026 BRC2 and First Ride sales by month = Master Total Fee by site and class-date month, all 8 range-course pairs; BRC2 = BRC2W + BRC2P = $37,912; First Ride $7,821; ARC and Other $0 every month, no negative month; 2026 sales total $1,602,640, = base.

Items 1, 2, 4, 6, 7 met. The Download my edits Summary's range rows add to its totals (553 classes, 4,589 students, $1,743,331). Item 3 met as test 4; the only moved totals are the Students and Classes 2026 ones (4,604 to 4,590 students, 566 to 558 classes), which item 7 names.

Risk R1 (not a finding): raw unrounded figures differ from the base beyond the 12th digit (largest 1.5e-11) because sums are added in another order; e.g. the Download my edits Summary rent 172332.43733176068 against 172332.4373317607. No shown or rounded figure changes.

Not checked: item 5 (ONE VIEW last) and item 7's "told to him", neither a property of the page; Download my edits as .xlsx bytes (it checked plannerSheets() data); the page inside ONE VIEW, or with typed edits or a saved plan; screenshots by eye.

Its mistake, as reported: src.py's first run printed the Master sheet's Class column values (class codes) with their sums to its console, and wrote them as keys into src_out.json. It re-ran keyed by Course, which overwrote src_out.json. [...] Background shells: NONE STARTED.

## Angie's check of its folder after the hand-back
Both code scans, run by Angie at about 17:45 on 2026-11-30 over every file in the checker's folder, found 0 codes: code_scan.py (1,813 class data codes) and master_code_scan.py (703 Master Class codes). The codes it printed remain in the app's record of that agent's run, which Angie has not touched.
