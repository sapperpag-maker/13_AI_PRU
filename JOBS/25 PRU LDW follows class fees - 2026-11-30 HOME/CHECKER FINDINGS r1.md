# Job 25 - blind checker r1, hand-back as received (2026-11-30)

Angie files the checker's hand-back from the session's record. A helper writes no report file (M-3069). Every figure, verdict and finding is as received; its bullet lists are set on fewer lines. Checker ANGIE-HOME-W30b-C25, Opus; its bench is `C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 25 blind check - ANGIE-HOME-W30b-C25\` (PROGRESS.md md5 70d406ac067954509693595a9702fed7, read off disk by Angie).

Launcher's hand-back search: Angie ran `C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 24 margin - ANGIE-HOME-W30b\prog\handback_search.py` on the agent's own transcript, `agent-a4f827cc393147021.jsonl`; its self-test finds a planted pipe.
- 18 shell commands. 5 carry a pipe, each a `cut -c` or `head` on a diff, grep or sed of the page copies on its bench. None follows a program run, and none is on the rules ask. No redirect, no delete.
- The hand-back does not name these 5.

---

PASS

FILES WRITTEN (all in the bench above):
- PROGRESS.md 3,465 B 70d406ac067954509693595a9702fed7
- make_plants.py 1,509 B b75151a72cf1f7faa1e75a4f21c2509f
- plant1_share_at_load.html 216,628 B 56f2e5f2d8122f541ef37fa19addeafd
- plant2_other_follows.html 216,616 B 40105f8f98dae2890fe31261b5ac5840
- plant3_base_off.html 216,582 B 855145c49b0fdcf9aa1eb10a781f570a
- plant4_note.html 216,557 B 26a2527dd048d514b8b8fece2fc1128c
- copies: job25 dec4131e.html 216,593 B dec4131e684f11fec728e8f8ee5cb12f; job24 dd790463.html 216,249 B dd790463caba1e1305995e1a6309494a; GOAL.md 2,270 B 396505698c0f5aeb3871284fba153771

WHAT I READ:
- office-review-adversarially, invoked first, before the rules ask.
- The rules ask at 22:56:54 EST, read whole in the app's own copy (lines 1-943, down to "LOGGED this ask").
- GOAL.md (md5 396505698c0f5aeb3871284fba153771), read whole.
- The two pages, with the md5s above; both copies match the launch.
- Nothing else in the job 25 folder. No OWN TESTS or CHECKER FINDINGS, no bench of Angie's, no checkpoint, no LAWYER verdict.

RESULTS BY POINT:
- Text diff (git diff --no-index): 4 changed places (+8/-6 lines), all trace to the goal:
  - The constants line: LDW27 unchanged, FEES27_BASE = 1620557.0257665261 added, LDW_RATE27 = LDW27 ÷ FEES27_BASE (items 1, 2).
  - planAgg: ldw = t.s × LDW_RATE27 (item 2). The other parts' line is unchanged (item 3).
  - The Prices note and the monthly row label (item 4).
  - The __PRU_TEST__ export adds LDW_RATE27 and FEES27_BASE.
- Test 1, fresh load with nothing typed: planAgg, gpBlocks, goalsCompare, budget, plannerSheets, rickFiles and the edits text, its time stamp left out.
  - 19,599 leaves each, 0 missing.
  - 18 numbers are not bit-equal; the largest gap is 1.82e-12.
  - 13 strings differ, all the download time stamp.
  - byMonth CSV (26 lines): largest gap 9.09e-13.
  - 0 figures differ by a cent or more.
  - Row = 70000.00000000004; LDW = 48973.19000000007; other parts = 21026.80999999997.
  - FEES27_BASE minus the sum of planAgg's class fees at his plan = 0. The rebuilt share is 0.030219973269274884.
  - Shown text of all 4 tabs: only 2 lines differ, both on Prices (the note and the monthly LDW label), figures unchanged.
- Tests 2 and 3, classes typed in and out by setState on unitMonths. 7 cases:
  - Woodbridge 2-Wheel June up to 9;
  - Manassas Mall 2-Wheel March down to 0;
  - Woodbridge 2-Wheel January, a month with no fees, up to 3;
  - 4 ranges in 4 months;
  - carried ARC, April;
  - Colonial Heights First Ride, November;
  - 9 ranges to 0 in December.
- The share was rebuilt from the page's own data: (70,000 − other parts at plan) ÷ class fees at plan. 0 fails in all 7 cases on each of these:
  - per month, LDW = fees × share, and LDW change = fee change × share, to the cent;
  - other parts unchanged (exact); untouched months' LDW unchanged (exact);
  - LDW block sales and GP moved by the LDW change, month by month;
  - the Goals row's 2027 sales and GP moved by the LDW change;
  - the Total's 2027 sales moved by fee change + LDW change;
  - the fee change equals the typed ranges' own fee change;
  - the Rick CSV's LDW and other columns match;
  - the Prices monthly LDW row's cells and year total match.
- Example, Woodbridge June: fees +$12,377.47, LDW +$374.05 (ratio 0.0302199733), row 70,374.05, Total sales +$12,751.52.
- Under a typed case, plannerSheets matches: the Summary LDW row 12 of 12 months; the Goals sheet row's 2027 sales 70,374.046961699.
- SELFTEST worst gap 7.28e-12. Resetting the state brings the row back to $70,000.
- Item 4: Prices reads "2027: $48,973, 3.02% of class fees, so that at your plan it and the other parts make $70,000; it moves with the class fees typed". The figure updates when classes are typed ($49,347 in the June case). The monthly row reads "Loss Damage Waiver, 3.02% of class fees".
- Test 5: 0 console messages, at fresh load and after all tests. All 4 tabs' shown text: 0 "Ã", "Â", "â€", U+FFFD.

PLANTED FAULTS AND WHAT CAUGHT THEM (the same harness for each):
- P1, the share applied to the plan's fees frozen at load: fresh load 0 differences, as expected. The typed tests caught it: 2 fails in and 2 out (June LDW stayed 5,729.97; it should be 6,104.02).
- P2, other parts made to follow fees: typed tests, 39 fails in and 39 out.
- P3, FEES27_BASE = 1,620,000: fresh load, 812 leaves off by a cent or more; 14 and 14 typed fails; 2 tabs' text differ.
- P4, the Prices note's "it moves with the class fees typed" cut: the shown-text compare caught it (numbers check 0 fails).
- P5, the job 24 page itself (old fixed spread): typed tests, 35 fails in and 35 out.
- Control, the real job 25 page: 0 differences on every check.

NOTES THAT DO NOT FAIL THE PAGE:
- The share shows rounded to 3.02%; the sums use the full share.
- The Prices note keeps "so that at your plan it and the other parts make $70,000" while the typed LDW figure moves. That fits goal item 4.

RISKS OR QUESTIONS FOR THE OWNER:
- Risk 1: FEES27_BASE is a typed constant, not worked out from his plan. Today it equals the plan's fees exactly (difference 0).
  - If his plan's starting classes or prices ever change in the file, the row would no longer be $70,000 with nothing typed.
  - P3 shows the fresh-load check catches that. Working the figure out at load would remove the risk.

WHAT I DID NOT CHECK:
- Typing through the page's own input boxes (setState only).
- Typed changes to prices, students per class or fill %.
- The class-code scan (no pattern held; no data file opened).
- The real downloaded xlsx and CSV files (plannerSheets and rickFiles only).
- Phone width; how the page looks.

MY OWN MISTAKES:
- A time "22:58" typed into PROGRESS.md without reading the clock, corrected to "between 22:57:03 and 22:57:27". One PROGRESS line says "clock not read at this step's end".
- The first plannerSheets check passed by default on a header row with no cells; caught, redone on the right row, 12 of 12.

TOKEN COUNT: UNRESOLVED. (The app reports 165,209 tokens, 56 tool uses.)

BACKGROUND SHELLS: broaeecir, python http.server on 127.0.0.1:8872, stopped by TaskStop; its closing line "[killed]" came after the last request at 23:00:29. No other shells.
