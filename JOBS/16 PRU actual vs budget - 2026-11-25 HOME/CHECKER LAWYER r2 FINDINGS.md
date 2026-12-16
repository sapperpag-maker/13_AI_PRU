# Blind check of job16 3ac9b54a.html (LAWYER round 2 repair) - FAIL, 3 findings, wording only, no wrong figure

Checker: a fresh blind agent launched by Angie (second account, ANGIE-HOME-a68be4b0), 2026-12-16. Bench: C:\AI_Building\AI_MISC\06 Benches\2026-12-16 PRU job 16 r2 blind check - ANGIE-HOME-a68be4b0-CHK\ (MY COUNTS.md 4,445 B, md5 7f575d2b, on disk before it opened the page; PROGRESS.md 1,367 B, 6ea49045). Its own FINDINGS.md was refused by the write tool; this file copies its hand-back's findings, filed by Angie.
This is the piece's 11th failed check.

## Findings (the checker's words, shortened)
1. Coaches tab has no rounding note, though the second verdict's F2 example (a coach's -4.4 pts against printed rates giving -4.3) is on that tab: 0 of 948 Coaches states carry it (app.js renderCoaches). Confirmed by Angie: r2_today.json, tab coaches, "Rounding" absent.
2. The note's words understate: it says a total "can differ by a dollar or a student", but 24 printed totals are off by $2 or $3 (e.g. COGS Jan to Nov 2027B, lines $578,077 against $578,074), and it does not cover gross profit, where 38 printed GPs are $1 off sales less cost (e.g. Manassas - Mall 2027B $293,898 - $99,906 printed $193,991). The planner's Goals note covers gross profit. Not re-counted by Angie.
3. Double full stop "rounded.. 2027B" on Students and Classes, Prices and 2027 Goals (SRC_ACT ends in the note's full stop and its callers add ". "). Confirmed by Angie: r2_today.json, once on each of those three tabs.

## The 9 points
Fixed: 1 margin card, 2 half-dollar, 3 header date (through a synthetic workbook), 5 COGS column, 6 course codes, 7 trim, 8 viewport (375 in the Browser pane), 9 Prices label. Not fully fixed: 4 the rounding note (findings 1-3).

## Nothing that was right is now wrong
All 3,360 states of old and new page at 1280 walked: 0 differ beyond the allowed changes; Coaches identical in all 948 states. The page rebuilds byte for byte from Angie's programs. Its own counts (2026: 520 classes, 4,350 students, $1,579,732) match. Its 4 planted faults were caught.

## Risks (not findings)
1. trk-data.goals27 and trk-meta.coach_md5 are read by no code.
2. A 2026 class whose week ends in 2027 would put a 2027 date in the 2026 header (none in this file).
3. An unknown course code goes to Other, but the note names only REPLC, SKRT, BRMHD (none in 2026).
4. build_tracker.py's usage line lists 7 arguments; it takes 8.

## The checker's view on the shape
Options: A (its pick) one fixed "how to read this page" note, written and checked once; B copy the planner's notes tab for tab, tested by string match; C Sergio rules that wording-only findings are reported, not failed.

## Not checked
The live ONE VIEW frame, a real phone, Light theme, 2027B cell by cell against the live planner, Coaches against a fresh count, a real 2027 file.
