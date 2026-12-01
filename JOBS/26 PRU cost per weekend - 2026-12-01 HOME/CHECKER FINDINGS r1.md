# Job 26 - blind checker r1, hand-back as received (2026-12-01)

Angie files the checker's hand-back from the session's record; a helper writes no report file (M-3069). Verdict, figures and findings are as received, set on fewer lines. Checker ANGIE-HOME-W30b-C26, Opus; bench `C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 blind check - ANGIE-HOME-W30b-C26\` (PROGRESS.md md5 caaaf8061130cf879a827a8ed4f4fc05, its findings on disk at 00:50:59).

Piece: job26 e19ad186.html, md5 e19ad186ed9712761822797af18159ae. Goal md5 207a1d2e7ccdbc8475100a96285105e6.

**FAIL** - failed checks on this piece: 1.

## Failing findings
- F1 (goal item 2, test 1): the page spreads $57,284.07 of 2026 coach cost with no range, not the goal's $49,390.57; the extra $7,893.50 is BRC2's no-site coach cost. The page's cost26 equals the checker's rebuild in 9 of 9 ranges: the code does what it says, not what the goal says.
- F2 (goal item 6): the page's stored 2026 data differs from the book in rows 17 and 72 (rent moved to row 17), while rows 18 (Total Cost of Sales) and 78 (Total Facility) still equal the book, so the stored 2026 data no longer adds to its own totals. No shown figure and no download cell carries these rows.

## Passed
Weekend recount 9 of 9 ranges and every month (Clarksburg 26, Colonial Heights 27, Fairfax GMU 18, Manassas GMU 24, Manassas Mall 43, Newport News 47, Stafford 17, Virginia Beach 31, Woodbridge 35); cost per weekend per range; fresh-load identity (largest gap 1.5e-11); classes typed move sales, cost 0; weekend boxes typed (Clarksburg +2,074.74, Stafford -4,664.56, exact, no other range moved); margin 65.50% vs 64.68%; 2026 and 2027 columns; share and fixed lines equal the book's 2027; 2027 sales equal job 25 and the book every month; Rick files carry rent per site (165,511.13) and range aid 3,750 in cost of sale; 0 console errors; 0 bad characters on 4 tabs; 32 changed regions from job 25, each traced to a goal item.

## Planted faults
- plantA (coach cost follows classes): caught by the fresh-load identity, test 2 and test 3.
- plantB (Stafford 2026 weekends 18): caught by the recount and test 3.

## Notes and questions as received
- Q1: which spread is right, $49,390.57 or $57,284.07.
- Q2: the page holds 7 of the 11 values of the class data's Course Code column (course-type names used as labels, and in a code comment); job 25, accepted, holds the same 7. Do course-type names count as class codes?
- Rick's fixed 2027 Salaries may already include range aide, so the 3,750 range aid may count twice (job 25 the same).
- Not checked: the real download button, phone width, Dirt Bike and New initiatives beyond text, the non-range block beyond totals.
- Its own mistakes: one read of the rules answer over 150 lines; PROGRESS.md batched; two bench files hold verbatim page and book text with a course-type value.
- Background shell bbt6q5xau (port 8876) stopped, "[killed]".

## What Angie did with it
- F1: his Q69 "Share $57,284.07 (Recommended)". The goal's wording is fixed; the page is unchanged on this point.
- F2: his Q70 "no that rent can stay in facility line. only the RNAGES rent is COGS", then Q71 "No, all of it is range rent". The 2026 totals now follow the rent move (rows 18, 20, 78, 80); the goal's item 6 says so. Rebuilt as job26 27edef1a.html.
