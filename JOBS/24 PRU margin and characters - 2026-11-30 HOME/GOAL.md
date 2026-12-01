# GOAL - job 24: margin % 2026 against 2027, and no weird characters

His yes: Q49 "Build it (Recommended)", Angie's chat, 2026-11-30.

His words, Angie's chat, 2026-11-30, with a screenshot of 2027 Goals:
- "weird characters."
- "Also i need to tosee how the margin% changes."
- His Q41: "Results + a card (Recommended)".
- His Q42: "Work out 2026 by range".
- His Q43: "Scale to the books (Recommended)".

Built on the accepted page job23 9ebfda00.html (job 23 folder, md5 9ebfda007569248e223a6164ff53a5f3).

## What the finished page shows
1. **No weird characters.** Every character shows as written, on every tab and in Download my edits: ×, ·, ÷, – and —, where today they show as "Ã—", "Â·" or "â€". The page gets a line telling the browser its text is UTF-8.
2. **A margin card on 2027 Goals,** beside 2027B gross profit: 2027B gross margin (gross profit ÷ sales), the 2026 margin, and the change in points.
3. **Results by range gets three new columns:** Margin 2026, Margin 2027B and Change (points). This applies to every row with sales, and to the Total.
4. **2026 gross profit by range is now counted.** It replaces "not counted" (Q42, Q43):
   - Each range's 2026 coach cost uses the planner's own rate per class type, the same one-coach or two-coach rate as 2027, applied to that range's 2026 classes.
   - Each range's 2026 rent uses its weekend rate × the weekends of its 2026 classes, plus storage, the same way as 2027.
   - Both are then scaled, so the ranges' coach cost adds to the company's 2026 Cost of Sales and their rent to its 2026 Rent (budget workbook PRU-pl, as the page already uses).
   - The 2026 Total gross profit stays $1,058,440, and the margin 64.1%.
5. **The office's reading, for your yes (R-0553):** the company's whole 2026 Cost of Sales and Rent are spread over the ranges and ARC and Other. So "Loss Damage Waiver, other parts and range aid" and "Manual Log: class date against weekly summary" carry no 2026 cost: their 2026 gross profit equals their 2026 sales.
6. A short note under Results by range says that 2026 gross profit by range is the planner's estimate, scaled to the books.
7. **2027 2-Wheel coach cost follows 2026's mix of one and two coaches.** His words: "Margin should go up in 2027, we are increasing the price", "why does it stay flat?"; Q45 "Find why first (Recommended)"; Q46 "Check it against 2026 (Recommended)"; Q47 "Yes, counts only (Recommended)"; Q48 "Use 2026's mix (Recommended)".
   - Today every 2027 2-Wheel class is costed with two coaches at $1,050.
   - The 2026 class data (sheet Sergio 2026, distinct Instructor names per Class Code) shows 433 2-Wheel classes: 17 with no coach named, 211 with one, 200 with two, 5 with three.
   - Each range's 2027 2-Wheel classes are now costed in its own 2026 share: one-coach classes at the page's one-coach rate, $625 (Class Data, 2027 Projections, already on the page); two-coach classes at $1,050.
   - The office's reading, for your yes (R-0553): classes with no coach named are left out of the share; three-coach classes count as two (the page has no three-coach rate); a range with no 2026 2-Wheel class keeps two coaches. A coach cost typed for a range still wins.
9. **The row "Loss Damage Waiver, other parts and range aid" has $70,000 of 2027B sales.** His words, on job24 72d97ad0.html: "LDW make it 70k for 2027b"; his Q51 "The whole row (Recommended)". Other parts stay $21,026.81; Loss Damage Waiver is $70,000 less other parts ($48,973.19), spread over the months as class fees are. The office's reading (R-0553): it is a fixed amount, so the row stays $70,000 whatever is typed on the plan.
10. **2026 coach cost by range is Rick's actual cost by site.** It replaces item 4's coach estimate; rent stays item 4's estimate. His Q52 "Rick's actual by site (Recommended)", 2026-11-30.
   - Each range's 2026 coach cost is its own 2026 cost of sale in Rick's 2026 detail (src-2026, the page's own data).
   - ARC and Other carries ARC's own cost ($580, at Manassas Mall) and HD's ($6,850, tied to no site), and no share of the spread. His Q53 "Give HD's cost to ARC and Other", 2026-11-30.
   - The rest tied to no site ($57,284.07) and the gap to the books ($6,932.38), $64,216.45 in all, are spread over the nine ranges in proportion to their own cost, so coach cost still adds to the 2026 Cost of Sales and the Total stays $1,058,440.
   - Item 6's note now says coach cost is Rick's actual by site and rent the estimate.
   - The blind checker r1's notes, fixed: in Download my edits the margins and the change show to one decimal, the margins headed "(%)"; the change is the difference of the two margins as shown; a 2-Wheel line with one or two coaches by month says "one, or 2026's mix, by month".
8. **Nothing else changes:**
   - every 2027 figure but 2-Wheel coach cost and what follows from it (gross profit, margin, the P&L's Cost of Sales and both Download for Rick files' 2027 cost rows);
   - every 2026 sales, class and student figure;
   - both Download for Rick files, but for item 7;
   - the P&L tab, but for item 7.

## The office's readings made while building (R-0553); his Q50 "Keep all five (Recommended)", 2026-11-30
- Item 7's share is counted on the same 2026 classes the page shows (2-Wheel courses BRCE, BRCEM, BRCES, BRCR, BRCSA; a class with a student started or complete): 408 classes, every one with a coach named. The 433 above counted every class code, cancelled ones too.
- A 2-Wheel class the plan already costs with one coach (6 students or fewer) stays at $625; the mix replaces only the two-coach rate.
- 2026 coach cost by range uses the same rates, 2-Wheel at its range's 2026 mix; 2026 rent uses the 2026 weekend rate (not the 2027 renewal). Typed 2027 figures never move 2026.
- Download my edits' 2027 Goals sheet repeats the table, so it carries the 2026 gross profit by range and the three margin columns too.
- On Prices, a 2-Wheel line costed at the mix shows "2026's mix" where it showed "two" coaches.

## The tests that say it shows it
1. A scan of the shown text of every tab, every range and Download my edits finds no "Ã", "Â" or "â€". The page's first lines carry the UTF-8 line.
2. A program rebuilds, from the page's own data and the 2026 classes by range, month and type, each range's 2026 coach cost and rent, and checks:
   - that coach cost adds to the company's 2026 Cost of Sales and rent to its Rent, to the cent;
   - that every range's 2026 gross profit equals sales less both;
   - that the rows add to $1,058,440.
3. Every margin shown (card and table) = gross profit ÷ sales for that row and year. The change is the 2027B margin less the 2026 margin, in points. Each is rebuilt by a program to 0.1 point.
4. Every 2026 sales, class and student figure, and every 2027 sales, class and student figure, is identical to job23 9ebfda00.html. In both Download for Rick files, only the 2027 cost and profit rows differ from job 23. The only text differences from job 23 are items 1 to 7.
7. Item 7: a program counts, from the class data, each range's 2026 2-Wheel classes with one and with two coaches (counts only, never a name). It rebuilds each range's 2027 2-Wheel coach cost by month, and checks it to the cent against the page. 2027 sales do not move.
5. A planted fault (one range's 2026 rent left unscaled) is caught by test 2.
6. No console error. The class-code scan finds 0.
9. Item 10: a program rebuilds each block's 2026 coach cost from src-2026's cost of sale by site and the spread, and checks it to the cent against the page; coach adds to the 2026 Cost of Sales; every change shown equals the 2027B margin less the 2026 margin, both rounded to 0.1; against job24 446d635e.html no 2027 figure moves. A planted fault (one range's share of the spread left out) is caught.
8. Item 9: the row's 2027B sales are $70,000.00; Loss Damage Waiver ÷ class fees is the same in every month; against job24 72d97ad0.html only the row's and the Total's 2027B sales and gross profit move, by the same amount, and in Rick's files only the 2027 lines of "PRU figures by month.csv".
