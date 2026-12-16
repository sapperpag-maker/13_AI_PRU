# Job 16, blind check r2: FAIL, 7 findings (the checker's words, filed by Angie)

Page checked: job16 388b434b.html. Checker's own file: C:\AI_Building\AI_MISC\06 Benches\2026-12-15 PRU business tracker job 16 - ANGIE-HOME-8da50e18\CHECKER r2\FINDINGS.md. Second failed check on this piece: under R-1916 the piece stops and goes to Sergio before a third round.

1. Bookings marks are wrong. Jan to Nov read "2027 (bookings)" and Dec reads "2026 (held and booked) 2027 (bookings)", but there are no 2027 rows. Angie confirmed the cause in app.js: `booked()` marks every 2027 month because 2027 comes after the file's year.
2. The ARC and Other mark appears only on the 2027 Goals tab. On the Cost of goods sold tab, ARC and Other 2026 shows $7,430 cost and $7,430 cost per class with no mark. The Total row's $1,128 cost per class includes it.
3. A total mixes bases and is not marked. The 2027 Goals "Total, class fees" row for 2026 Actual, and the KPI cards, include ARC's $7,430 cost against $1,393 of ARC fees: cost $586,516, GP $993,216, margin 62.9%.
4. The note's wording is wrong. It says "ARC, Dirt Bike and other classes", but the planner says ARC and Other carries ARC's and HD's own cost (his Q53), and Dirt Bike is never in the P&L.
5. The warning for a range with no 2027B rate shows only on the 2027 Goals tab, not on the Cost of goods sold tab, which shows $0.
6. The 2027 Goals KPI cards ("Sales $", "Gross profit", "Gross margin") show 2027B class fees only: $1,639,412, $1,046,225, 63.8%. The planner's cards show $1,716,625, $1,123,438, 65.4%.
7. Year totals compare part-year 2027 Actual with full-year 2027B, with no note. With data to mid-March: 10 students against 4,569, -99.8%. This follows from his Q20.

Found right by the checker:
- Tests 1, 2 (tables), 3, 5 and 6.
- Test 4, apart from findings 1 and 5.
- r1 repairs 3, 5, 6, 8, 10 and 12 (the note).
- No cents shown; no student personal data.
