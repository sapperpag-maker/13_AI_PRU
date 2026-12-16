# Job 16, blind check r4: FAIL, 5 findings (the checker's words, filed by Angie)

The page checked was job16 9820e77d.html. The checker's own file: C:\AI_Building\AI_MISC\06 Benches\2026-12-15 PRU business tracker job 16 - ANGIE-HOME-8da50e18\CHECKER r4\CHECKER r4 FINDINGS.md. This is the fourth failed check.

1. The Cost of goods sold month table's 2026 month cells (Jan $8,436 to Dec $13,801) and its year-to-date 2026 cell carry no *, though each holds ARC and Other's cost.
2. Once 2027 has data, the 2027 Goals note gives $586,516 (the full year) as "year to date". The figure to Mar 14 is $61,465.
3. Once 2027 has data, the Months box changes the Year rows and the notes but not the cards and tables. The Year rows then say "full year" while showing January to March.
4. "2027 Actual so far" on the Year rows includes bookings after the file's date: 47 students, against 32 on the year-to-date row.
5. Cut 2027B counts are fractions shown as whole numbers, so the percentage looks wrong. Example: Woodbridge 3-Wheel, "2027B: 0 · +121.4%", where the real figure is 0.45.

Is the shape the problem: partly. Findings 2 to 4 come from the page running two bases at once (the months picked and the year to date). The checker's alternatives:
- (a) Once 2027 has data, hide the Months box.
- (b) Put the full-year goal in one card per tab, so every table row is year to date.
- (c) Build the notes' figures the same way as the tables.
- (d) Show cut counts to one decimal.

The checker found the rest right:
- tests 1 to 6 and 8, with 1,155 year-to-date values matching its own model;
- repairs 1, 2, 3, 4, 6 and 7;
- no cents shown, and no student data.
