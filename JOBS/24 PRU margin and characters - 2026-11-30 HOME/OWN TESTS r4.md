# Job 24 - Angie's own tests, round 4 (not a verdict)

Page: `C:\AI_Building\AI_PRU\JOBS\24 PRU margin and characters - 2026-11-30 HOME\job24 dd790463.html`, md5 dd790463caba1e1305995e1a6309494a, 216,249 bytes (bench: `...\out\job24 TEST4.html`).
Built by `C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 24 margin - ANGIE-HOME-W30b\prog\build_j24d.py` from job24 a88dd0c4.html: 4 exact swaps, each found once (his Q53 "Give HD's cost to ARC and Other": HD's 2026 cost goes to ARC and Other; the comment and the two notes say so).
Run in the browser at http://localhost:8824, 2026-11-30, nothing typed. Round 3 (page a88dd0c4) is overtaken by this round.

| Test | Result |
|---|---|
| 9 Rick's actual by site, HD to ARC and Other | `test_j24.py`: ranges' own $356,291.25; ARC and Other $7,430.00 (ARC $580 + HD $6,850); spread over the nine ranges $64,216.45. `check_j24.js`: 0 fails; coach adds to $427,937.70, rent to $164,739.64, rows to $1,058,439.84; every change equals the two shown margins' difference. |
| 5 planted faults | Woodbridge rent unscaled and Clarksburg's share of the spread left out: 4 fails, all caught. |
| 1 characters | Students and Classes, Prices, 2027 Goals and Download my edits: 0 "Ã", "Â" or "â€"; browser reads UTF-8. |
| 6 console, codes | No console error from the page (the tab's one 404 is my earlier probe of `__nope__`; the page's only request is 200). `code_scan.py`: 0 codes in the page, expected.json, build_j24d.py, test_j24.py, GOAL.md and OWN TESTS r3.md. |
| 4 nothing else | 2027 coach by unit and month: 0 fails; the 4 swaps touch only gp26ByBlock's cost line, one comment and two notes. |

Results by range, read from goalsCompare (2026 margin and 2027B margin to 2 decimals, change in points as the page holds it): Total 64.10, 65.10, +1.0; Manassas Mall 65.92, 66.22, +0.3; Woodbridge 56.78, 58.58, +1.8; Fairfax 63.04, 66.17, +3.2; Manassas GMU 65.14, 64.36, -0.7; Colonial Heights 64.88, 65.84, +0.9; Stafford 58.08, 62.13, +4; Newport News 62.83, 63.59, +0.8; Virginia Beach 64.49, 64.07, -0.4; Clarksburg 64.70, 63.74, -1; ARC and Other 67.34, 60.80, -6.5; Loss Damage Waiver row 100.00, 94.64, -5.4.
