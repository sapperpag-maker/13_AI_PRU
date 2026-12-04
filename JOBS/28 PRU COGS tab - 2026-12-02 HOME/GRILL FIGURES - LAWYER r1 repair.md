# Job 28, figures for the grilling after LAWYER round 1 FAIL (2026-12-04)

Idea: repair the COGS tab (job28 452ac268) for LAWYER's two findings. Kind: something to build (a repair).

| Fact | Figure | Source |
|---|---|---|
| What exists | The tab prints whole dollars. Each cell is rounded on its own, and each total is rounded from the unrounded sum. | LAWYER verdict, finding 1; the checker's c06_page_real.txt |
| Gaps where printed lines miss the printed total | 19, each $1 to $3. The largest is coach by range, Year column: lines add to $421,008 against a total of $421,005. COGS Year: $586,518 against $586,516. | c06_page_real.txt, lines "GAP ..." (C:\AI_Building\AI_MISC\06 Benches\2026-12-04 PRU job 28 check - LAWYER-HOME-1201) |
| Wrong figures | 0. 190 printed figures tie; unrounded, every gap ties to the cent. | verdict, "What ties" |
| Hidden numbers | 14: Nov and Dec rent by range, kept in the page's data and never printed (the tab blanks months after the 10th). Two of them, Manassas Mall's, feed the build's storage check. | verdict, finding 2; c06 "HIDDEN" line |
| Typed numbers | The card-1 note types November and December rent posted so far ($11,614.95 and $6,232.95) into the code instead of working them out from the data. | verdict, finding 2 (line 747) |
| His orders | "Everything you proof. Lines must adds up to the total. Hidden rows with numbers are a threat." Given in LAWYER's chat, 2026-12-04. | C:\AI_Building\AI_LAWYER\TODO.md, row of 2026-12-04 (his words relayed by LAWYER, not read at source) |
| What was tried | 4 checks: 3 blind (8, 2, 2 findings) and LAWYER's. None found a wrong figure. Each found new wording or display points. | CHECKER FINDINGS r1-r3.md, SHORT CHECK r4 PASS.md, the verdict |
| Book total to keep | COGS 2026 $586,516.45; Cost of sales $421,005.32; Rent $165,511.13. | verdict "What ties"; OWN TESTS r1 |
| Limit | The 2026 tables have 12 month columns plus Year. Printing cents widens every cell by 3 characters. | the page, card "2026 by month" |
| Rounding rule elsewhere in the office | No rule in the rules program on rounding or adding up (asked "before building", searched for round/total/hidden). | rulebook.py get --who Angie --job All --moment "before building" |
| Other tabs | Not checked here: whether 2027 Goals and the other tabs have the same rounding gaps. They are job 27's accepted pages and outside job 28. | NOT YET KNOWN |

## Questions no file answers (for Sergio)
1. Cents or whole dollars on this tab.
2. If whole dollars: which figure gives way when the rounded lines and the Book's total disagree, the total (no longer the Book's to the dollar) or one line (moved by $1-3).
3. Nov-Dec rent by range: print it as a "posted so far" row, or take it out of the page.
4. Whether the other tabs get the same proof (outside job 28).
