# Job 28, my own tests, round 6: the repair after LAWYER round 1 (2026-12-04). Not a verdict.

Page: `C:\AI_Building\AI_PRU\JOBS\28 PRU COGS tab - 2026-12-02 HOME\job28 0ca0a96e.html`, 249,022 bytes, md5 0ca0a96ecc127eb1a3b9e65d076ad139, built by `build_j28.py` from job27 0d7e6227.html. The plan is `PLAN - LAWYER r1 repair.md`; his answers are Q27-Q29, and Q31 "Yes, build it (Recommended)".
The new tab code was written on the bench as r5_render.js and put into build_j28.py by r5_splice.py, which also cuts Nov-Dec out of the data. The add-up check is j28_addup_check.js. All three are on C:\AI_Building\AI_MISC\06 Benches\2026-12-03 PRU job 28 COGS tab - ANGIE-HOME-6ee23baf.

## What changed
- Every table prints whole dollars that add up across (months to Year) and down (lines to total).
- Each total keeps the Book's rounded figure: COGS $586,516, Cost of sales $421,005, Rent $165,511.
- Where 12 rounded months miss the rounded year, the biggest month gives way (Q28). Inside a total, the largest lines are nudged first (Q27). Each line's Year is its own rounded year, nudged where it must be.
- The course table and cost per class use the printed figures, so they agree with the cards above.
- The page's data holds Jan-Oct only (Q29). November and December rent posted so far is kept as its two sums and printed in card 1's note, worked out by the build ($11,615 and $6,233), not typed.
- Loud failure: if any table cannot be made to add up, or lines miss their total by more than $12, the tab shows "This tab stopped: a table does not add up" and logs an error.
- The sources line now says only the coach payroll entry's part of 72200 is taken (LAWYER's W1).

## Tests
| Test | Result | How |
|---|---|---|
| Every table adds up | PASS | j28_addup_check.js: 51 row checks and 116 column checks, 0 fails |
| The check can fail | PASS | 1 printed cell planted +$1 gives 2 fails; restored, 0 |
| Largest nudge | $1.31 in one cell; each line's Year within $1 of the ledger (Newport News coach $49,024 against $49,025; Woodbridge rent $31,449 against $31,450) | page test hook cogsDev(), and each Year against cogsData() |
| No hidden numbers | PASS | no array in the page's data is longer than 10 months, except storage (12, all printed) |
| Loud stop | PASS | cogsR1 with lines $97 off its total throws; with nothing to nudge it throws |
| 2. Each month = the Book | PASS | cogsData(): 0 fails, all 12 months |
| 4. Other tabs equal job27 | PASS | the same four text hashes |
| KPIs | COGS 2026 $586,516; 2027B $593,187; coach $383,404; rent $147,260 | as printed |
| Console | no error on this build (the one listed came from an earlier load) | |

Change from the plan: the plan said the build would refuse to write the page. Instead the page itself refuses to show the tab, and my add-up check runs in the browser, because the build has no browser to draw the tab.
Superseded: job28 452ac268.html (LAWYER round 1). Unsaved trial builds ef4a7ef4 and edddd4fc go to the one trash.
