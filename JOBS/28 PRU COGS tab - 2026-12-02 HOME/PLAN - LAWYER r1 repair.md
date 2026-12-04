# Job 28: plan to repair the COGS tab after LAWYER round 1 (grill-me, 2026-12-04)

## His answers, in his words
- Q27 "Whole dollars, nudge a line".
- Q28 "Nudge the biggest month (Recommended)".
- Q29 "Take them out (Recommended)".
- Q30 "Later, own job (Recommended)".
- His order in LAWYER's chat, 2026-12-04, relayed by LAWYER: "Everything you proof. Lines must adds up to the total. Hidden rows with numbers are a threat."

## What this is for
LAWYER failed job28 452ac268 on two findings. No figure is wrong (190 printed figures tie). The two findings:
- 19 places where whole-dollar lines miss the printed total by $1-3.
- 14 numbers in the page's data that are never printed.
This repair makes every printed line add up to its printed total and leaves no unprinted number in the page.

## Done looks like
- Every table on the tab adds up exactly as printed: across each row (months to Year) and down each column (lines to total).
- Totals keep the Book's rounded figure. COGS 2026 prints $586,516; Cost of sales $421,005; Rent $165,511.
- Where 12 rounded months cannot add to the rounded year, the biggest month gives way by $1-2 (Q28), and its lines with it.
- Inside a total, the lines are nudged largest-first (Q27).
- The page's data holds no number that the tab does not print. Nov-Dec rent by range is gone (Q29). The note's Nov-Dec posted rent comes from the build's own run, not from typed values.
- The build refuses to write the page if any printed total misses its printed lines, or if any data number is never printed.

## Not doing
- Cents (his Q27).
- The other tabs' rounding: later, as its own job, on the TO DO list (Q30).
- Any change to a figure beyond the $1-3 nudges.
- Anything on the 2027B cards beyond the same add-up rule.

## What we know
- 19 gaps, each $1-3; 14 hidden numbers; 0 wrong figures. Source: the LAWYER checker's c06_page_real.txt, on C:\AI_Building\AI_MISC\06 Benches\2026-12-04 PRU job 28 check - LAWYER-HOME-1201.
- Book totals for 2026: COGS $586,516.45, Cost of sales $421,005.32, Rent $165,511.13. Source: Book 02 round 24, sheet PRU P&L, rows 124-126, tied by four checks.
- The figures file: GRILL FIGURES - LAWYER r1 repair.md, in this folder.

## What we assumed
- That one nudge rule can serve every table on the tab. If wrong: a table where a row and a column both need a nudge in the same cell. The build's add-up check would catch it loudly.
- That "nudge a line" may touch the 2027B tables as well. If wrong: they keep the planner's own rounding and fall outside the check.

## What we must test first
Slice 1, the "2026 by month" card. Round it, nudge it, and have the add-up check pass in both directions. Then plant a $1 change and watch the check fail.

## The data
Unchanged: the weekly GL (7a47228e), the account map (3337860a), the Book (3819079b) and the class data (281b2239), as named on the tab. Nov-Dec rent by range is dropped from the page's data block.

## How it fits
- One rounding function on the page: round the totals to the Book, then nudge, largest line first, so the lines meet the total. Every table prints through it.
- In build_j28.py, a check that renders nothing. It reads the same rounded tables, and stops the build if any row or column misses.
- The page's test hook gets the same check, for my own tests and the checker.

## Build order
1. The rounding function, plus the add-up check on card 1 (slice 1).
2. Every other table on the tab goes through it.
3. Nov-Dec rent by range comes out of the data. The note's figure is computed and printed.
4. The hidden-number test: every number in src-cogs is either printed or used only by a named build check, and none is left in the page.
5. My own tests, including the plants. Then a fresh blind check, then LAWYER round 2.

## The checks, and how a silent wrong answer is caught
- Loud: the build stops on any add-up miss or any unprinted number.
- The tests plant a $1 change and an extra hidden number, and both must go red.
- Goal tests 1-5 are rerun.
- The blind checker re-derives every printed figure, every add-up and the hidden-number count.

## Stop and ask Sergio before
- A nudge larger than $3 anywhere.
- Any table where the rule cannot make both directions add up.
- Any change to the other tabs.
- Any further failed check: it would be the piece's 5th.

## Risks and early signals
- A nudged line differs from the ledger by $1-3. Signal: a reader ties one line to the GL. The note says lines are rounded to meet the Book's totals.
- Every check so far has found new display points. Signal: the next check finds wording, not figures. Answer: stop and ask Sergio, as above.

## Figures still waiting
The 19 gaps and 14 hidden numbers come from one program, the LAWYER checker's c06. LAWYER read that program's output at source; no second agent re-derived it. The repair's own add-up check will re-derive them. Until then this plan is not called checked.
