PASS

# Blind check r3 - job 27, page job27 a4d11e4f.html (md5 a4d11e4f4edccb5c7e8e5170fef583be)

Checker: job agent ANGIE-HOME-6ee23baf-C27R3, 2026-12-01, HOME. Written before opening any builder claim file, earlier bench, LOG.md or checkpoint.
Goal: GOAL.md (md5 4468c758d84842029acf089b43824eb0), its section "Changed by his answers after blind check r1" governing items 1-2 and tests 1-2.
Base: job26 cf1473d3.html (md5 cf1473d32858640ee419ada65bf7b2b6).

## Findings (figure faults)

NONE. 0 failing findings.

## Wording slips (change no figure; not findings)

S1. The Prices tab note under the site table (the line beginning "* No 2026 classes of this type at this site") and the Sources footer on every tab state the class rule as "one site, course and class date" with no mention of the December 27 ARC exception. The exception is written only in the Students and Classes note shown under the Classes measure (all 112 Classes-measure views). The counts follow the exception (Prices 565, December 30), so no figure is wrong; the rule as stated there would give one class more.

## Risk (not a finding)

R1. SOURCE MAP section 7 (job 03) says Class Data is "not a source (low priority)", yet the page's 2027 ARC price ($199, 2027 Projections M20) and the ARC coach rule (J20 $390 one coach at 6 or fewer, I20 $580 two coaches above 6) come from it. Same on the base; not changed by job 27.

## Observation (not a finding)

O1. Download for Rick, ARC and Other sheet, "Students per class" in months with no class reads 5 (base 4): the new year average, 10 students / 2 classes. An average row; it feeds no total.

## What was checked, with population and could-fail case

1. Every cell of all 13 plannerSheets() sheets, base against new, timestamp normalised: 5,424 cells compared, 102 differ. Each is an ARC line, a total ARC feeds (classes, students, class fees, Loss Damage Waiver, other parts, sales, coach cost, gross profit, margin) or the 2027 Goals sources sentence. SELFTEST object unchanged. "Download my edits" differs only by its timestamp.
2. Full on-screen text of all 18 tabs (4 top tabs, Summary, 12 sites, ARC and Other), fresh load, word diff; plus 336 views (14 subtabs x 3 measures x 8 class filters). Every change is ARC-fed or a note.
3. Fix 1: Prices "2027 classes" box reads "544 / 542 on the site rows + 2 ARC ... 565 held or booked in 2026 (Manual Log)". Done.
4. Fix 2: the ARC exception is in the Download for Rick, sheet 2027 Goals, the sources sentence near the top, and in the on-screen 2027 Goals note (two places). Done.
5. Fix 3: the December 27 note ("at two sites, counts as one class at Manassas Mall") shows in the Classes-measure view of Students and Classes, all 112 such views; 0 on the base. Done (see S1 for the two places that still state the plain rule).
6. Re-derived from the Manual Log (eb48a496-2026_PRU_Manual_Log_v3.xlsx, md5 37c427cf4078f449459b532e4d8e9377, sheet Master, columns B to E plus fee, notes flag and class date as sums and counts): 21 ARC rows; 11 with a 2026 class date, fee sum $2,159 (April 7 rows $1,393, December 4 rows $766); row 899 (Manassas Mall, 2026-04-12) carries a cancel/refund note; 10 kept: Manassas Mall 04-12 6, Manassas Mall 12-27 3, Woodbridge 12-27 1. Page: 2026 ARC 10 students (April 6, December 4), 2 classes, December at Manassas Mall, Woodbridge ARC 0, 2026 ARC sales $2,159 (April $1,393, December $766). Match.
7. 2027B ARC: classes April 1, December 1; students 6 and 4, year 10; price $199 (Class Data 2027 Projections M20); sales $1,194 + $796 = $1,990; coaches 1 and 1 at $390 (J20, 6 or fewer), year $780; gross profit $1,210, margin 60.8%. Match.
8. Totals fed: Summary 2027 students April 530 to 531, December 88 to 92, year 4,564 to 4,569; 2027 classes December 14 to 15, year 543 to 544. 2027 Goals: 2026 classes 523 to 524, students 4,360 to 4,365; 2027B 544 classes, 4,569 students; sales $1,715,584 to $1,716,625 (+995 class fees +30.07 Loss Damage Waiver +16.79 other parts = +1,041.86, shown +1,041); gross profit $1,122,786 to $1,123,438 (+1,041 - 390 coach = +651, shown +652, rounding of unrounded parts). Loss Damage Waiver moves at 3.02% of the class-fee change (30.07 / 995), the whole row at 4.71%. Manual Log 2026 class count: December 31 to 30, year 566 to 565 (one class fewer, the Woodbridge December ARC merged); the April class stays (6 other rows). Summary months panel 2026 classes 558 to 557; registrations 4,590 to 4,589; Prices 2026 registrations 4,604 to 4,603.
9. Whole students: 546 numeric cells on "Students" rows of the 13 sheets, 0 non-whole (could fail: 197 of 330 "Students per class" cells are decimals); 0 Students lines with a decimal in 336 views.
10. Goal tests (amended): 1 PASS (10 students, 2 classes on ARC and Other and 2027 Goals); 2 PASS (1 and 1 classes, 6 and 4 students, 10, sales at $199, coaches 1 and 1); 3 PASS; 4 whole students PASS, job 26 own tests NOT RUN (blind clause); 5 PASS (every tab's sources footer names the class code to count classes).

## What I did NOT check

- The GL (2026 YTD 101E): no refund line not re-read; the goal leaves 2026 ARC sales at $2,159 regardless.
- Job 26's own test file (blind clause); only the page's own SELFTEST object, unchanged.
- The Manual Log 2026 class count (565) from scratch; only its change from the base (one class).
- The undated Master rows 4,613 to 4,866 (known open point, out as on the base).
- Typing into the plan boxes (edits behaviour) beyond the fresh-load state; dark theme.
- Every figure of the default view through tie_out.py: only 3 cell-sourced ARC figures were run through it; the counts were re-derived by my own program (item 6).
