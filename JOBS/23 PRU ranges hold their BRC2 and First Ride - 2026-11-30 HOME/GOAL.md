# GOAL - job 23: each range holds its own BRC2 and First Ride

His words, Angie's chat, 2026-11-30:
- After Rick's round 15 message on hidden BRC2 and First Ride rows: "you need to fix teh planner accordingly".
- His Q26: "Range holds its own (Recommended)".

That option reads: each range shows its BRC2 and First Ride on its own tab, in the P&L by range and in Results by range. The other tab keeps ARC only, so nothing is counted twice, and totals do not change. This replaces his 84 of job 19, which put every BRC2 and First Ride class on the "ARC, BRC2, IME and Other" tab.

Built on the accepted page job22 011333f1.html (job 22 folder).

## What the finished page shows
1. A range = its site's 2-Wheel, 3-Wheel, BRC2 and First Ride, in 2027, and in 2026 as far as item 7 allows, wherever the page shows a range:
   - the plan tab's range picker;
   - the Students and Classes tab;
   - the P&L by range: sales, coach cost, rent and gross profit;
   - Results by range on 2027 Goals: 2026 classes and students from job 21's count; 2026 and 2027 sales, gross profit, classes and students;
   - the per-range sheets of Download my edits.
2. The tab and row now called "ARC, BRC2, IME and Other" holds only what has no range: ARC (carried with no site), HD, and any class at a site with no range. It is renamed "ARC and Other".
3. Every 2026 total is unchanged from job22 011333f1.html. Every 2027 figure, the P&L and both Download for Rick files change only through items 8, 9 and 10.
4. Where a range had a note saying its BRC2 and First Ride are counted on the other tab, that note goes.
5. ONE VIEW is updated last, when he says he is done with changes.
6. The course called First Ride, Start or IME is named First Ride everywhere the page shows it: tabs, rows, notes and downloads (Download for Rick excepted, which must stay byte-identical, item 3). His words, Angie's chat, 2026-11-30: "first ride IS start which is IME. You use First Start only"; his Q28: "First Ride", and typed again: "First Ride".

7. Where the 2026 figures come from (his Q30, Angie's chat, 2026-11-30, "REMS for 2026 (Recommended)", after his question to Q29: "does REM show the range"). The Manual Log files every BRC2 and First Ride student and sale of 2022 to 2026 under "All Locations", with no range; REMS (job 21's count) has the site of every 2026 BRC2 and First Ride class and student, and no sales. So:
   - 2026 BRC2 and First Ride classes and students, by range, come from job 21's count, on Results by range and on Students and Classes (students and classes views);
   - 2026 BRC2 and First Ride sales, by range, come from the Manual Log's sheet Master (column Total Fee, by Site and Class Date month), which is where the page's 2026 BRC2 ($37,912) and First Ride ($7,821) sales already come from (his Q32, Angie's chat, 2026-11-30, "Build it", after his words "You have the classes ranges and students in REMs, You have the money in the log ... What is your obstacle?"); all of 2025 stays on "ARC and Other", with a short note saying the Manual Log's summary has no range for it;
   - the consequence, the office's reading of Q30, told to him in the next reply: on Students and Classes, 2026 students and classes add the Manual Log's 2-Wheel, 3-Wheel, ARC and HD to REMS's BRC2 and First Ride, so that tab's 2026 totals move from the Manual Log's to that mix. Item 3's "unchanged" holds for every other total.
8. 2027 = 2026 + 20 classes, 543 in all (his words, Angie's chat, 2026-11-30, on Rick's budget sheet: "didn we say 20 class? 10 beach 10 clarcksburg", "do 20 total more for 2027"; his Q36 "Total 543 (Recommended)"). Job 22's method is unchanged but for the number of extra 2-Wheel classes: 16, 8 at Clarksburg and 8 at Virginia Beach, spread as in job 22 item 2, then the holiday rule (job 22 item 2b), which adds a net 4 elsewhere. This replaces job 22's 26 extras (his Q16 "+5%", Q18).
9. 2027 discounts (his Q37, Angie's chat, 2026-11-30, "Yes, take them off (Recommended)", after "keep discounts" and his "33 how much is it?"): each 2027 2-Wheel student's fee is the price less $75,945 / 3,890 and each 3-Wheel student's less $18,213 / 453, the 2026 discount per student (Manual Log, sheet Master, 2026 class dates, Disc $ / students; 2-Wheel = BRCE, BRCEM, BRCES; 3-Wheel = 3WBRE, 3WBRM). The price shown stays $389. LDW, a % of class fees (his earlier rule), follows the lower fees. The Prices tab's Discounts card says so and gives the 2027 total off. The discount sits inside each range's class sales, with no line of its own (his Q38 "Inside sales (Recommended)", after Rick's pick; the Manual Log's 2026 Total Fee is itself after Disc $, so 2027 and 2026 are both net).
10. Rick's sheet shows 2026 BRC2 and Start by site (his "34 yes", Angie's chat, 2026-11-30). Rick writes his own Book. The page's Download for Rick detail file adds, as measure revenue_manual_log, the page's 2026 BRC2 and First Ride (IME) sales by site and month from the Manual Log's Master sheet, BRC2 including the BRC2P (his Q39 "Put it in (Recommended)"); every other row of both files changes only through items 8 and 9.

## The tests that say it shows it
1. Each range row's 2026 classes and students on Results by range = job 21's out_2026_TEST4.json for that site (2-Wheel, 3-Wheel, BRC2, IME); "ARC and Other" = ARC and any site-less row. Rows add to 523 and 4,360.
2. Each range's 2027 classes = the sum of PLAN0 unitMonths for that site's four types; rows add to 543.
3. P&L by range: every range's sales, coach cost, rent and GP rebuilt by program from the page's own units; the rows add to the P&L totals to the cent.
4. Every 2026 total identical to job22 011333f1.html; outside PLAN0 and items 9 and 10 the page differs from TEST2 (the page before item 8) in nothing; no console error; class-code scan 0.
5. A planted fault (one range's BRC2 left on the other row) is caught.
6. A scan of the page's shown text and its Download my edits finds no "IME" and no "Start" naming the course.
7. On Students and Classes, each range's 2026 BRC2 and First Ride classes and students = job 21's count for that site; "ARC and Other" shows no 2026 BRC2 or First Ride classes or students, and keeps all of their 2025, with the note.
8. Each range's 2026 BRC2 and First Ride sales, by month, = the Manual Log's Master Total Fee for that site and Class Date month; "ARC and Other" shows no 2026 BRC2 or First Ride sales; the 2026 sales total of every view is unchanged.
9. Item 8: with nothing saved, 2027 classes total 543; each range, type and month = job 21's 2026 + the extras (Clarksburg 8, Virginia Beach 8, spread as job 22 item 2), then job 22's holiday rule; the same method with 26 extras gives back job 22's PLAN0 exactly; Download for Rick's 2027 classes are 543 and its 2027 sales equal the P&L's Total Sales.
10. Item 9: each 2027 2-Wheel and 3-Wheel unit's class fees = students x ($389 less the discount per student), recomputed by program from Master's Disc $ and the page's students; the 2027 total off is about $92,821; the note shows it.
11. Item 10: the revenue_manual_log rows add, by type and site, to Master's 2026 Total Fee (BRC2 = BRC2W + BRC2P: Manassas Mall $23,971, Woodbridge $11,718, Colonial Heights $2,223; IME: Woodbridge $3,168, Manassas Mall $1,980, Newport News $1,188, Virginia Beach $792, Colonial Heights $693); every other 2026 row of both Rick files is identical to job22 011333f1.html's.
