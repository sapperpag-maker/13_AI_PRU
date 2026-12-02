FAIL

# Job 27 blind check r1: CHECKER FINDINGS (blind checker ANGIE-HOME-6ee23baf-C27R1, 2026-12-01)

Piece: C:\AI_Building\AI_PRU\JOBS\27 PRU ARC 2026 is the 11 paid - 2026-12-01 HOME\job27 c683d876.html, md5 c683d87697e06884a95bfdf55f5a7bfa (checked).
Goal: GOAL.md in the same folder, md5 da8b685777539f200051b232c56d759b (checked).
Base: C:\AI_Building\AI_PRU\JOBS\26 PRU cost per weekend - 2026-12-01 HOME\job26 cf1473d3.html, md5 cf1473d32858640ee419ada65bf7b2b6 (checked).
Sources read: Manual Log copy cited by the page, C:\Users\Sergio\.claude\uploads\034bc097-973b-403b-8a90-c7678efdb939\eb48a496-2026_PRU_Manual_Log_v3.xlsx, md5 37c427cf4078f449459b532e4d8e9377, sheet Master; Class Data f32ce509-Class_Data.xlsx in the same folder, md5 542d634b60f1ae711f43206c20ba6503, sheet 2027 Projections; GL C:\AI_Building\AI_Financials\00 Raw data\GL\2026 YTD 101E GL History Detail Postings - All Accounts.csv, md5 94ae1ff9841d3de6bc9903402e32874b.

## Failing findings

1. **2026 ARC classes: the page shows two different counts, and test 1 fails.** The 2027 Goals table (ARC and Other row, Classes 2026) and the download's 2027 Goals sheet show 2. The ARC and Other tab, class filter ARC, Classes view, row "2026 classes" shows Apr 1, Dec 2, total 3 (the same in the base). Test 1 needs that tab to show 2. In the Manual Log, Master, the 2026-12-27 ARC rows hold two class codes at two sites: MANMALL R261227-ACPS1, 3 rows (rows 4571, 4573, 4576), and WOOD R261227-ACPS42, 1 row (row 4605). The page's own rule (on its Classes note) says "A 2026 ... ARC ... class is one site, course and class date", and that gives 3 classes in 2026: April 12 MANMALL, December 27 MANMALL, December 27 WOOD. The goal says 2 and so does his Q3 ("2 classes, 11"), so this clash between the goal and the source is one for him. 2027B carries 2 classes because of that count.
2. **One of the 11 is marked as a refund in the Manual Log.** Master row 899 is one of the 7 April 12 rows (class A260412-BMNM1, MANMALL, fee $199). Its NOTES cell reads "CANCEL/REFUND". Goal item 1 says no refund shows in the Manual Log either, and this row shows that is not true. Under his words "all that havent got a refund", the log gives 10 (April 6), not 11. The GL check cannot settle it. GL 462xx-30, store POW: 46201, 46202, 46205, 46206 and 46209 carry only "Repeating" journal lines, one lump a month (credit lines 5/4/0/2/0; credits $21,179.00 / $12,780.00 / $0 / $2,073.00 / $0; debit lines 0). With no line per student, "no debit line" cannot prove that a single $199 refund never happened. This is a question for him. If April is 6, it moves the 2026 students (11 to 10, April 7 to 6) and the 2027B April figures (students 7 to 6, sales $1,393 to $1,194). April's coach count is not affected: 6 is "6 or fewer", so it would drop to 1 coach ($390). That means the coach cost moves too, from $580 to $390.

## Slips (wording and record; listed under R-1831, not a new round)

3. The 2027 Goals note says "2026 classes and students are from the class data (REMS, cancelled classes out; ...)". The ARC row's 2026 students (11) now come from the Manual Log's paid rows, not from the class data, so for ARC the note names the wrong source.
4. In the page's src-2026 detail rows, all 4 December 2026 ARC students sit at Woodbridge (classes ARC Woodbridge Dec 1, students ARC Woodbridge Dec 4). The log has 3 at MANMALL and 1 at WOOD. I found no figure on screen that this changes, because ARC stands under All Locations.

## Observation against the goal's wording (not a wrong figure, R-1830)

5. Goal item 3 and test 3 say every other P&L line equals cf1473d3 to the cent. Loss Damage Waiver and Other parts move with ARC's fees, under the job 25 rule (3.02% of class fees):
   - Summary, LDW: April 5,704.36 to 5,716.39; December 957.47 to 981.53; year 49,512.93 to 49,549.01.
   - Other parts, year: 27,653.13 to 27,673.28.
   - 2027 Goals, "Loss Damage Waiver and other parts": 77,166.06 to 77,222.30.

   The figures follow the accepted rule. The goal's wording does not cover them, so it needs his word.

## What passed (counted this session)

- Full plannerSheets() diff, base against piece, fresh load with nothing typed: 13 sheets each, 5,424 cells compared, 107 differ. Every one of the 107 is an ARC line, a total ARC feeds, or the LDW and Other parts lines (finding 5). No other range, class, month, price or rent cell moved.
- On-screen text diff: 18 tabs x 10 views (180 views). The only lines that differ are the ARC lines and totals, the sources note, and the LDW and parts lines.
- 2027B ARC: classes April 1 and December 1; students 7 and 4, year 11; sales $1,393 + $796 = $2,189 = 11 x $199; coach $580 (April, 2 coaches) + $390 (December, 1 coach) = $970; GP $1,219; margin 55.7%.
- Price agreement: the page's ARC price is 199 = Class Data, 2027 Projections, M20 (2027 prices) 199. Coach rates I20 580 and J20 390 match. They agree.
- Whole students: 698 cells checked in each page (52 Students rows, plus the 2027 Goals student columns), 0 not whole; a planted 5.5 is caught. "Students per class" shows 5.5 and 7 (an average, allowed).
- Test 5: the sources note reads "class code (to count classes), course, first date, site and status only"; src-extra wk26.source carries "Class Code to count classes".
- Manual Log: 2026 ARC rows with a class date: 11 (April 12: 7, $1,393; December 27: 4, $766 = 3 x $199 + $169), total $2,159, no negative fee rows.
- SELFTEST of both pages: worst 3.93e-10 at "Total Operating Expenses Jun", the same in both.

## Not checked

- Job 26's own tests (test 4's second half): the blind clause forbids opening them.
- The .xlsx file that "Download for Rick" makes: I compared its source, plannerSheets(), but did not build the file. "Download my edits" on a fresh load was not compared.
- Typed edits, saved state, dark mode.
- Figures that did not change against the base were not tied back to their source again; they rest on cf1473d3's LAWYER PASS.
- The undated Master row 4725 (class A260412-BMNM1, $199, no note): not in the 11 under the goal's class-date rule; whether it is a paid student is UNRESOLVED.

## Note on the launch

The Manual Log path the launch named (2026 PRU Manual Log v.3 - saved 2026-11-08.xlsx, md5 86b028981ea8da38b4feac6da584fecf) holds only 2 sheets ("Copy of 2026 Summary", "Copy of WklyConsolidating Wd") and no Master sheet. I used the copy the page cites (md5 37c427cf).
