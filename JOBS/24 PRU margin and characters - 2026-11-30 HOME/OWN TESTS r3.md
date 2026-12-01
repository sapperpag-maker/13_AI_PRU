# Job 24 - Angie's own tests, round 3 (not a verdict)

Page: `C:\AI_Building\AI_PRU\JOBS\24 PRU margin and characters - 2026-11-30 HOME\job24 a88dd0c4.html`, md5 a88dd0c48d924b7c7221913d41777335, 216,153 bytes (bench: `...\out\job24 TEST3.html`).
Built by `C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 24 margin - ANGIE-HOME-W30b\prog\build_j24c.py` from job24 446d635e.html: 9 exact swaps, each found once (GOAL item 10, his Q52 "Rick's actual by site (Recommended)", and the blind checker r1's notes 1, 3 and 6).
Run in the browser at http://localhost:8824, 2026-11-30, nothing typed.

| Test | Result |
|---|---|
| 9 Rick's actual by site | `test_j24.py` now takes each block's 2026 coach cost from src-2026 cost_of_sale by site: ranges $356,291.25, ARC and Other $580.00 (ARC at Manassas Mall), spread over the nine ranges $71,066.45 (site "All" $64,134.07 + gap to PRU-pl row 16 $6,932.38). `check_j24.js`: 0 fails; coach adds to $427,937.70, rent to $164,739.64, rows to $1,058,439.84. Every change equals the 2027B margin less the 2026 margin, each rounded to 0.1: 0 fails. |
| 5 planted faults | expected_planted.json (Woodbridge rent unscaled; Clarksburg's share of the spread left out): 4 fails, all caught. |
| 1 characters | 4 tabs and Download my edits: 0 "Ã", "Â" or "â€"; browser reads UTF-8. |
| Download my edits | 2027 Goals sheet: headers "Margin 2026 (%)" and "Margin 2027B (%)"; margins and change in style 4 (#,##0.0); Total row 64.10 / 65.10 / 1. |
| Prices labels | 2-Wheel lines read "2026's mix" (6) or "one, or 2026's mix, by month" (3); 3-Wheel and BRC2 lines unchanged. |
| 6 console, codes | No console error from the page (the one 404 in the tab is my earlier probe of `__nope__`). `code_scan.py` (1,813 codes, self-test finds a planted one): 0 in the page, expected.json, build_j24c.py, test_j24.py, cos26_probe.py, code_scan.py and CHECKER FINDINGS r1.md. |
| 4 nothing else | 2027 coach by unit and month: 0 fails against the rebuild; gp26ByBlock is read only by the 2027 Goals table and its sheet, so no 2027 figure and no Rick file moves (by the 9 swaps). |

Results by range now, read from goalsCompare (2026 margin and 2027B margin to 2 decimals, change in points as the page holds it): Total 64.10, 65.10, +1.0; Manassas Mall 65.49, 66.22, +0.7; Woodbridge 56.31, 58.58, +2.3; Fairfax 62.55, 66.17, +3.7; Manassas GMU 64.72, 64.36, -0.3; Colonial Heights 64.45, 65.84, +1.3; Stafford 57.55, 62.13, +4.6; Newport News 62.42, 63.59, +1.2; Virginia Beach 64.11, 64.07, 0; Clarksburg 64.32, 63.74, -0.6; ARC and Other 97.45, 60.80, -36.7; Loss Damage Waiver row 100.00, 94.64, -5.4.
