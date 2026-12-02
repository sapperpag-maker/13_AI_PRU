FAIL

# Job 27 blind check, round 2: findings

Checker: job agent launched from ANGIE-HOME-6ee23baf, machine HOME, 2026-12-01. Blind: written before any builder file, earlier verdict or round 1 bench was opened.

- Piece: `C:\AI_Building\AI_PRU\JOBS\27 PRU ARC 2026 is the 11 paid - 2026-12-01 HOME\job27 e1b7e31e.html`, md5 e1b7e31e88acf48d271f2f43b808183a.
- Goal: `GOAL.md` in that folder, md5 6ce394246506509b5501a7c603f9d34d, read with its section "Changed by his answers after blind check r1".
- Base: `C:\AI_Building\AI_PRU\JOBS\26 PRU cost per weekend - 2026-12-01 HOME\job26 cf1473d3.html`, md5 cf1473d32858640ee419ada65bf7b2b6.

## What was checked, and how

1. **Every cell of every `plannerSheets()` sheet, base against new.** Both pages loaded fresh in their own frames, localStorage empty, nothing typed. 13 sheets, the same row counts (77,45,45,21,21,45,29,37,37,37,15,108,11). The download time line was set aside. Values and styles were compared.
   - Result: 101 cells differ, every one an ARC line or a total it feeds: Summary rows 4-9, 11, 12, 14, 26, 37, 48; ARC and Other rows 5-7, 9, 10, 12-14; 2027 Goals rows 5, 15, 16, 22, 23, 25, 99, 100, 102, 104, 107. No style differs.
   - "Download my edits" (`editsText()`) differs from the base only in its time stamp and in three ARC plan cells: December classes 0 to 1, April students per class 5 to 6, December students per class empty to 4.
2. **The on-screen text of 339 views on each page.** Every Students and Classes sub-tab was read under Students, Sales $ and Classes, with every class filter, and so were the Prices, 2027 Goals and New initiatives tabs. The two pages' texts were then diffed line by line.
   - Result: every differing line is an ARC figure or a total it feeds, except finding 1.
3. **The Manual Log** (md5 37c427cf4078f449459b532e4d8e9377), sheet Master: 4,865 non-blank rows, 21 with course ARC.
   - 11 rows carry a 2026 class date, $2,159 in all. One of them, row 899 (April), carries a refund or cancel note.
   - That leaves 10: April 6 at Manassas Mall, December 3 at Manassas Mall and 1 at Woodbridge.
4. **Class Data** (md5 542d634b), sheet 2027 Projections, row 20 (ARC): 2 coaches $580 above 6 students, 1 coach $390 at 6 or fewer; 2027 price $199.
5. **The GL** (md5 94ae1ff9): every POW 462xx-30 line, read as sums only. 5 accounts, 55 lines, $0 of debits, 0 debit lines.

## Round 1 findings, each re-checked

| r1 | What it said | Now |
|---|---|---|
| 1 | 2026 ARC showed 3 classes on the Classes view | FIXED. ARC and Other tab, class ARC, Classes view: "2026 classes: 2", "2027B classes: 2". The by-year table shows 2026: Apr 1, Dec 1. |
| 2 | Row 899 (refund) was counted | FIXED. The 2026 Manual Log ARC is Apr 6, Dec 4, 10 in all, on screen and in CARRIED (n and s26). The 2026 sales stay $2,159, because the d series is unchanged. |
| 3 | The 2027 Goals sources note gave REMS as the source of ARC's 2026 classes and students | NOT FIXED in the download, and half fixed on screen: see finding 2 |
| 4 | The December detail sat at Woodbridge | FIXED. The download's detail rows show 2026 ARC classes at Manassas Mall Apr 1 and Dec 1, students Apr 6 and Dec 4. The site table shows Manassas Mall ARC Dec c1 s4 and Woodbridge ARC 0. |
| 5 | Loss Damage Waiver and other parts move with the fees | Checked. The rate is LDW_RATE27 0.0302200 (shown as 3.02%), on +$995 of fees: +$30.07, and Other parts +$16.80. Both keep the 4.71% row share. |

## Goal tests, against the amended targets

| Test | Result |
|---|---|
| 1. The ARC row and 2027 Goals show 2026 ARC 10 students in 2 classes | PASS: 2027 Goals ARC and Other shows Classes 2026 2 and Students 2026 10. The ARC and Other tab shows 2026 classes 2 and 2026 registrations 10. |
| 2. 2027B ARC: classes Apr 1 and Dec 1; students 6 and 4, year 10; sales at the Projections rate; coaches | PASS on classes, students and sales: $1,194 + $796 = $1,990 = 10 x $199. Coach cost is $390 in April and $390 in December, 1 coach each, which follows goal item 2's rule ("one at 6 or fewer"). Goal note: test 2's literal "coaches 2 in April" was not amended when April became 6. The page follows the rule; the goal's line is stale. |
| 3. Only the ARC lines, the totals they feed and the sources note change | FAIL: see finding 1. A total fed by the ARC classes did not move. |
| 4. Whole students on every tab | PASS: 39 Students rows, 516 cells in plannerSheets, 0 non-whole. 339 on-screen views, 0 decimal student lines. A planted 6.5 was caught. |
| 5. The sources note names the class code | PASS on screen: "class code (to count classes)". |

## FINDINGS (each fails the piece)

1. **The Prices tab's 2026 class count still counts the December ARC as 2 classes.**
   - Where: the KPI "2027 classes", whose text reads "566 held or booked in 2026 (Manual Log)". It is the same 566 on the base and on the new page, from `EXTRA.classes2026` = [4,20,65,63,81,60,55,58,51,46,32,31], December 31, unchanged.
   - Under his Q6 (one December ARC class), the Summary's own Manual Log count of 2026 classes moved from 558 to 557 (December 28 to 27). The ARC and Other count moved from 10 to 9. This total did not move.
   - My recount of the Master sheet: classes by site, course and class date, students divided by seats and rounded up. It gives December 31 only with the December ARC counted as 2 classes (Manassas Mall and Woodbridge). With his one class it would be 30, and the year 565.
   - Caveat: my recount is not an exact copy of the page's array. It gives 565 on the old basis, against the page's 566: January 5 against 4, July 54 against 55, October 45 against 46. December matches.
   - So the figure should read 565, unless its builder shows it does not count ARC. It is a total fed by the ARC classes, left out of the repair (test 3).
2. **Round 1 finding 3 is not fixed in "Download for Rick", and the on-screen note still opens with the wrong claim.**
   - In the download, sheet 2027 Goals, row 3 reads: "2026 classes and students are from the class data (REMS, cancelled classes out): counted to November 20; ...". There is no ARC exception anywhere in the workbook (searched for "REMS", "paid and not refunded" and "Manual Log": no hit beyond row 3 and the row 17 label). Yet that sheet's ARC and Other row carries 2026 classes 2 and students 10 from the Manual Log.
   - On screen, the 2027 Goals note still begins "2026 classes and students are from the class data (REMS, cancelled classes out; ...)". Only a later sentence adds "(REMS; ARC's from the Manual Log's Master sheet, paid and not refunded)".
   - The label does not match what was summed (pru-figures-tie-out step 4). This is the same class as round 1's finding 3. If Angie rules it a wording slip under R-1830/R-1831, the verdict still stands on finding 1.

## Wording slip (listed under R-1831; it does not decide the verdict)

- **S1.** The ARC and Other tab note says: "A 2026 2-Wheel, 3-Wheel, ARC or HD class is one site, course and class date". The December ARC sat at two sites on one date and is shown as one class at Manassas Mall (his Q6). The note does not say so.

## Numbered risk (unresolved; it does not decide the verdict)

- **K1.** Master rows 4613 to 4866 are 254 rows with no WE Dt and no class date. Among them are 3 ARC rows whose class code carries a 2026 date:
  - row 4725 (April 12), with no refund or cancel note;
  - rows 4726 (August 16) and 4828 (June 21), each with a refund or cancel note.
  - The page counts by class date, as the accepted base does, so these rows are out. What that block is, and whether row 4725 is an April student, no file I read says. The fact that would settle it is the Manual Log keeper's meaning of that block.

## What I did NOT check

- A full tie-out of every default-view figure to source. Unchanged figures were only shown equal to the accepted cf1473d3, and a comparison proves them the same, not correct. The tie-out covered the changed ARC plan inputs (price and coach cost), plus the Master recount and the GL sums above.
- Which GL account is ARC's. The GL Description column was not read, per the skill's limit, so "no refund line" is unverified. Only "no debit line" was checked. The GL holds October dates too.
- The xlsx bytes of "Download for Rick" as a file. Its content was checked through `plannerSheets()`.
- Charts as pictures. Only their legends and the text were read.
