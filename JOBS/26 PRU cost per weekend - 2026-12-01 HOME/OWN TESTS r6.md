# Job 26 - Angie's own tests, r6, on job26 b0caacea.html (2026-12-01)

Not a verdict (R-0012). Piece: job26 b0caacea.html, md5 b0caacea9f1c3fdc8f0840e2912255de, 223,626 bytes; build_j26.py from job25 dec4131e.html, book md5 5dd00c6bb42f63a2931582f61711c905, class data md5 3b6c96821e3ed93f5d5c9a2ae2b7349b.

**Why there is a round 6.** LAWYER passed round 5 (af093a60, verdict a21c9eb5), and he accepted it (Q80). LAWYER then failed Rick's round 22, because it printed part-students (his 41 in LAWYER's chat, "Whole students (Recommended)"). Those came from af093a60's Download for Rick: 15 month figures, all from Q77's extra classes being spread over months.

His Q83, "Whole in the plan (Recommended)":
- each extra class sits whole in one month (largest remainder, never above the month's surplus);
- each unit's months are rounded by largest remainder to its year's students rounded.

The r6 tests were all run on a fresh load, with the browser's saved draft cleared first.

| Test | Result |
|---|---|
| 12. Whole students | Download for Rick: 0 of the 2027 student rows have a decimal (15 on af093a60). Download my edits: 494 "Students" cells, 0 decimals. On screen, all 18 tabs: decimals only in "Students per class" (an average). PASS |
| 12. Totals | 2027 students 4,564, as af093a60. Class fees 1,638,417.44 (+169.19); Loss Damage Waiver and other parts 77,166.06 (+7.97, = 4.7098% of fees); sales 1,715,583.50 (+177.15). By range: Clarksburg +94.42, Virginia Beach +107.76, Woodbridge +19.79, Fairfax −52.78, the rest 0. PASS |
| 1. Cost | coaches 413,965.32 + rent 165,511.13 = 579,476.45, as af093a60: students do not move cost. PASS |
| 5. 2026 | diff_extra.py, af093a60's build against this one: no 2026 cell changed; totals add. PASS |
| 7. Console, codes | no console message; code scan 0. PASS |

Gross profit 2027B: 1,715,583.50 − 579,476.45 = 1,136,107.05.

Not re-run: tests 2, 3, 6, 9 and 10 by hand. The 21 extra classes were not recounted here, so that is left to the checker.
