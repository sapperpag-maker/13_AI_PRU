# GOAL - job 26: cost of goods sold follows weekends, the page matches the book

His yes: Q68 "Build it (Recommended)", Angie's chat, 2026-12-01 (R-1879).

His words, Angie's chat, 2026-11-30 and 2026-12-01:
- Through Rick: "COGS follows weekends not number of classes. I need to see an increase of margin since we are increasing the price of classes, while coaches and rent is basically going to stay the same."
- Through Rick: "Cost of sale needs the prior column as well".
- Q59: "not as % compared to sales. as an average cost per weekend per range. This way I can see the margin increase by the higher class prices".
- Q60: "no only coaches and rent go in the Cost of Good sold."
- Q61: "Same classes as shown (Recommended)". Q62: "2026 actual per weekend (Recommended)". Q63: "Rick's share of sales".
- Q64: "A box per range (Recommended)". Q65: "Take the book's 2026 (Recommended)". Q66: "Its own line (Recommended)". Q67: "range aid goes into cogs".
- Q72: "Move aides' pay into COGS (Recommended)". Q74: "check how it grows, fixed by year or variable". Q75: "Per weekend, like coaches (Recommended)".
- Typed: "loss damage waiver should not lose anything, put it back at the same ratio to sales it had in 2026"; Q76: "Share of class fees (Recommended)".
- Typed: "the extra classes fill them at 10 students per class"; Q77: "Yes, extra classes at 10 (Recommended)". Q78 (after checker r3 FAIL, the second failed check): "Rebuild once, then check (Recommended)".

Built on the accepted page job25 dec4131e.html (job 25 folder, md5 dec4131e684f11fec728e8f8ee5cb12f; his Q57 "Accept (Recommended)").

## What the finished page shows
1. **Cost of goods sold is coaches, rent and range aid only** (Q60, Q67). Nothing else sits in it.
2. **Each range's 2027 coaches and rent = its 2026 cost per weekend × its 2027 weekends** (Q59, Q62). The 2026 cost per weekend is the range's 2026 actual coach cost and rent ÷ its 2026 weekends, counted from the classes the page shows (Q61). The 2026 coach cost with no range ($57,284.07: $49,390.57 with no type and $7,893.50 of BRC2 with no site; his Q69 "Share $57,284.07 (Recommended)") is spread over the ranges by their 2026 coach cost. **Range aides** (Q72, Q75): the book's 2026 Range Aide line (sheet PRU P&L, row 326, $30,750) ÷ the 2026 weekends (268) = $114.74 per weekend, × each range's 2027 weekends, inside its cost, no raise; the flat $3,750 goes. The aides leave Salaries (row 33): 2026 less $30,750 by the book's months; 2027 less those months × 1.05 ($32,287.50), as Rick's row 33 is 2026 × 1.05 (the office's reading).
3. **A 2027 weekends box per range** (Q64), starting at the range's 2026 count. With the boxes untouched, coaches and rent stay at 2026 cost per weekend × 2026 weekends; typing classes in or out moves sales, not cost. Typing weekends in or out moves cost.
4. **The margin rises with the 2027 prices**: with the boxes untouched, 2027 gross margin is above 2026's in total.
5. **A 2026 column beside 2027** for cost of goods sold, by range and in total ("prior column").
6. **The page's 2026 is the book's 2026** (Q65): every 2026 line equals Rick's round 19 2026 (sales $1,660,571.02), except that all the 2026 rent ($165,511.13) is range rent and sits in cost of goods sold, on its own line (Q66; his Q71 "No, all of it is range rent"); the 2026 totals follow the move, so Total Cost of Sales, Gross Profit, Total Facility and Total Operating Expenses each move by the rent and Operating Profit stays the book's. The 2026 aides ($30,750) move the same way, from Salaries into cost of sale (row 16); Operating Profit stays the book's.
7. **Expenses follow Rick's round 19**: the share-of-sales lines are the 2026 line ÷ $1,660,571.02 × each 2027 month's sales; his fixed lines as he has them (Q63).
8. **The Download for Rick files carry the new cost**, so the book can print rent on its own line (Q66) and range aid inside cost of goods sold (Q67).

9. **Loss Damage Waiver and other parts are their 2026 share of class fees** (Q76): the row, each month, = that month's 2027 class fees × (the 2026 row, $75,481.02 = the book's 2026 sales less the Manual Log's weekly summary, ÷ the 2026 class fees by class date, $1,602,640.00) = 4.7098%; Loss Damage Waiver keeps its 3.02% (job 25); the other parts are the rest. The notes on Prices say so. This replaces job 25's fixed $21,026.81 of other parts and the $70,000 row.
10. **Extra classes fill at 10 students** (Q77): for each range and course, the 2027 classes above its 2026 count (class data, the page's 2026 classes; First Ride is IME in 2026) get 10 students each; the others keep their students per class. The extra classes sit in the months where 2027 has more classes than 2026, in proportion to each month's surplus (the office's reading); a class moved between months is not extra.
11. **The notes name things as they now are** (checker r3): no note names "range aid" in the Loss Damage Waiver row; the 2026 gross profit note says it takes off the range aides.

## The tests that say it shows it
1. Fresh load: each range's 2027 coaches and rent equals its 2026 cost per weekend × its 2026 weekends, to the cent; the ranges add to the total; the $57,284.07 is spread and adds back to the cent; cost of goods sold has no line but coaches, rent and range aid.
2. Type extra classes in one range: its sales rise, its cost of goods sold does not move, its margin rises; the Loss Damage Waiver row rises by 4.7098% of the added class fees.
3. Type one more weekend in one range: its cost rises by exactly its 2026 cost per weekend (coaches, rent and $114.74 of aides); no other range moves.
9. Fresh load: the Loss Damage Waiver row = 4.7098% × class fees each month, to the cent; Loss Damage Waiver alone = 3.02% × class fees.
10. Fresh load: 21 extra classes (Woodbridge 2-Wheel 1, Fairfax 2-Wheel 1, Virginia Beach 2-Wheel 9, Clarksburg 2-Wheel 9, Woodbridge First Ride 1), each with 10 students, every other class as before; no unit whose 2027 classes do not exceed 2026's gets an extra class.
11. No note on the page names "other parts and range aid".
8. Fresh load: the range aides add to $30,750, each range's to $114.74 × its weekends; nothing sits in the Loss Damage Waiver block's cost; 2026 and 2027 Salaries are the book's less the aides, and the totals add up.
4. With nothing typed, the 2027 gross margin in total is above 2026's.
5. Every 2026 line on the page equals Rick's round 19 2026 file to the cent, but for the rent move of item 6, and the page's 2026 totals add up; every share-of-sales line equals his share × the month's sales.
6. A planted fault (cost following classes, not weekends) is caught by test 2.
7. No console error; no weird characters; the class-code scan finds 0.
