# PROGRESS - job 16, the PRU business tracker (ANGIE-HOME-8da50e18)

Bench: C:\AI_Building\AI_MISC\06 Benches\2026-12-15 PRU business tracker job 16 - ANGIE-HOME-8da50e18

- 2026-12-15 12:38:40 - goal and plan written and sent; his Q9 yes; job 30 dropped by his later words; goal revised (pru-dashboard becomes "PRU business tracker", Coaches tab kept with a year filter); his Q12 yes; Q13 four tabs; Q14 Class Data everywhere.
- 2026-12-15 13:07:45 - bench made; copied in: job28 9ec5d706.html (the live planner), job17 0fcfb06e.html (the live dashboard), Sergio PRU Class Data 12-15.xlsx (md5 965d81ad, 4,470,559 bytes).

- 2026-12-15 13:15 - tracker_count.py written and run on the 12-15 file: actuals.json (md5 775a5551, 14,945 bytes). Checks against job 17's own tests (OWN TESTS r1.md lines 13 and 20): 2024 595 classes, $1,532,390 fees; 2025 602, $1,535,475: both equal. 2026: 520 classes, 7 cancelled, $1,579,732 fees, 4,350 students.

- 2026-12-15 13:53:00 - page built: job16 f8496bbe.html; own tests r1 TEST: PASS after his Q17 "Leave them out (Recommended)" (OWN TESTS r1.md). Next: the blind check.

- 2026-12-15 14:13:06 - blind check r1 FAIL, 12 findings (CHECKER r1 FINDINGS.md; failed check 1 of 2 before the grill-me stop). His Q18 "Tracker layout, change the goal (Recommended)", Q19 "Include bookings", Q20 "Full year always". Repaired: job16 388b434b.html; own tests r2 PASS (OWN TESTS r2.md). Next: the blind check r2.
- 2026-12-15 - blind check r2 FAIL, 7 findings (CHECKER r2 FINDINGS.md). Second failed check: piece stopped, put to Sergio (R-1916) before a third round. His Q21 "Yes, fix all, recheck (Recommended)". His Q22, in his words: "the comparison YOY MTD. im not sure what you are doing, i need vsee it". He was sent the page as it stands (388b434b, not checked) and two screenshots. Round 3 waits for his reading of the page and of YOY MTD.
- 2026-12-15 21:13:19 - his Q23 "Yes, that" (year to date, same stretch of each year). Round 3 built: job16 f109f9a3.html; own tests r3 PASS (OWN TESTS r3.md). He was sent two pictures (a planted year-to-date example; the 2027 Goals tab). Blind check r3 launched.
- 2026-12-15 - blind check r3 FAIL, 7 findings (CHECKER r3 FINDINGS.md). Third failed check: stopped, put to Sergio.
- 2026-12-15 21:31:08 - his Q24 "Whole page to date (Recommended)", Q25 "Keep, say so". Round 4 built: job16 9820e77d.html; own tests r4 PASS (OWN TESTS r4.md). Blind check r4 launched; three FAILs so far, so a FAIL now comes with alternatives to the page's shape.
- 2026-12-15 - blind check r4 FAIL, 5 findings (CHECKER r4 FINDINGS.md); shape partly the problem (two bases at once). Stopped, put to Sergio.
- 2026-12-15 21:53:44 - his Q26 "One basis: year to date (Recommended)". Round 5 built: job16 a3c54651.html; own tests r5 PASS (OWN TESTS r5.md). Blind check r5 launched.
- 2026-12-15 - blind check r5 FAIL, 3 findings (CHECKER r5 FINDINGS.md), all on a 2027 page; every counted figure right. Stopped, put to Sergio.
- 2026-12-15 - his Q27 "Months only to date (Recommended)". Round 6 built: job16 a5124cab.html; own tests r6 PASS (OWN TESTS r6.md). Blind check r6 launched.
- 2026-12-15 - blind check r6 FAIL, 2 findings (CHECKER r6 FINDINGS.md): charts not cut to date on a 2027 page; bookings note wording. Every figure right. Stopped, put to Sergio.
- 2026-12-15 - his Q28 "Chart stops at the date (Recommended)". Round 7 built: job16 938ade29.html; own tests r7 PASS (OWN TESTS r7.md). Blind check r7 launched.
- 2026-12-15 - blind check r7 FAIL, 1 finding (CHECKER r7 FINDINGS.md): 2027 Actual shows before January's first file when a 2026 file carries 2027 bookings. Shape not the problem. Stopped, put to Sergio.
- 2026-12-15 23:03:54 - his Q29 "Blank until January (Recommended)". Round 8 built: job16 25628628.html; own tests r8 PASS (OWN TESTS r8.md). Blind check r8 launched.
- 2026-12-15 - blind check r8 FAIL, 2 wording findings (CHECKER r8 FINDINGS.md), only on a 2026 file holding 2027 bookings; every figure right. Stopped, put to Sergio.
- 2026-12-15 - his Q30 "Fix wording, recheck (Recommended)". Round 9 built: job16 6327604c.html; own tests r9 PASS (OWN TESTS r9.md). Blind check r9 launched.
- 2026-12-15 - blind check r9 FAIL, 2 wording findings (CHECKER r9 FINDINGS.md): 2027 header date; 2027 cards "no 2027 data yet" on a Dec file with bookings. Every figure right. Stopped, put to Sergio.
- 2026-12-15 23:36 - his Q31 "Fix both, go to LAWYER". Round 10 built: job16 31c363c5.html; own tests r10 PASS (OWN TESTS r10.md). CHECK REQUEST.md written; sent to LAWYER through Piston.
- 2026-12-16 - LAWYER round 1 FAIL, 1 wording finding: the "Gross margin, class fees" card on 2027 Goals prints "-" with no reason. No wrong figure. Verdict: C:\AI_Building\AI_LAWYER\Office desk\Verdicts\2026-12-16 Angie job 16 PRU business tracker round 1 - 31c363c5.md (4,730 bytes, md5 f9e0bc41). Tenth failed check: LAWYER is asking Sergio about round 2 (R-1916). No change made.
- 2026-12-16 - his answer in LAWYER's chat: "Accept as is" (no round 2; in the verdict, line 59). His Q32 in Angie's chat: "Accept, put it live (Recommended)". Accept record written by accept_record.py: job16 31c363c5.html.accept.json, tab pru-dashboard, RESULT: ACCEPTED 2026-12-13. Go-live request sent to the Brain through Piston.
- 2026-12-16 - LIVE on ONE VIEW in place of pru-dashboard, by the Brain on Sergio's 184 in Piston's chat, "Yes, put it live (Recommended)". The Brain reports Fly pru-dashboard.html md5 31c363c5... equal to the page, list BF, Brain commit 1ea1ed82b (the Brain's claim, not re-checked by Angie). Job 16 done.
- 2026-12-16 - a second LAWYER blind check of the same page (the second-account LAWYER), round 1, FAIL, 7 findings, no wrong figure: C:\AI_Building\AI_LAWYER\Office desk\Verdicts\2026-12-16 Angie job 16 PRU business tracker round 1 second blind check - 31c363c5.md (8,559 bytes, md5 30fe7f6c). Findings: F1 the 2026 header date when the 2026 sheet holds 2027 bookings; F2 printed lines miss printed totals by $1-3, with no rounding note; F3 the COGS month table lacks "2027 Actual vs 2026 Actual"; F4 the course-code mapping is not on the page; F5 hidden data blocks; F6 no viewport tag; F7 the Prices 2027B average against the planner's $389 list price. Sergio's answer to TEST B's 188, relayed by Angie second account (not read at source): "Live now, fix in round 2 (Recommended)". Round 2 is Angie's; the plan goes to Sergio first.

## What was found

- BAD NEWS: the 12-15 file holds less 2026 than the 11-26 file did: fees $1,579,732 against $1,588,136 (-$8,404), classes 520 against 522, cancelled 7 against 9, though it runs 4 weeks further. Source: tracker_count.py's print on the 12-15 file; job 17 OWN TESTS r1.md line 13 for the 11-26 file. TRACED 2026-12-15 (diff26.py, the bench's diff26.txt, 2026 Demand Analysis row by row): the whole -$8,404 is one row gone plus December bookings. The old file had a row "RESCH" at site CPSWB, week ending 2026-12-27, 52 students, $14,652; the new file has no such row. Other changes add $6,248, mostly December classes filling up (e.g. Manassas Mall week ending 12-13, +$2,653). Two cancelled rows left the file (Colonial Heights 10-11, Manassas Mall First Ride 11-22), so cancelled went 9 to 7.
- Sites with no 2026 range (WALDORF, WALDORF2, WINAPP2, WINAPP3, HAGERTWN: 2024-25 rows only) stand at ARC and Other; the tracker shows 2026 and 2027 only.

- Job 17's last count script (pru15_count.py c8f43289, cancelled classes out) is gone: its bench was emptied 2026-12-01. Only job 15's 16d75431 is on disk (bench W25). The cancelled-class rule is rebuilt from job 17's GOAL.md and checked against the live page 0fcfb06e's figures.
- The class data file 12-15, sheets "<year> Demand Analysis": 2024 654 class rows, last week ending 2024-12-22; 2025 739, 2025-12-21; 2026 578, 2026-12-20 (classes booked ahead count; cancelled ones go out by job 17's rule). Counted by cd_vals.py (scratchpad).
- 2027B is read from the planner page itself, run headless through its own test hook (window.__PRU_TEST__: planAgg, goalsCompare). Its default plan totals: sales $1,716,625, GP $1,123,438, 544 classes, 4,569 students. This is the plan built into the page (his plan, job 14). A plan saved later on ONE VIEW is not in the file and is not seen.

## The build, as designed

- Course to class: BRCE, BRCEM, BRCES, BRCR, BRCSA = 2-Wheel; 3WBRE, 3WBRM = 3-Wheel; BRC2W, BRC2P, BRC2M = BRC2; IME = First Ride; ARC = ARC (Rick's map, pru_gp_rebuild.py line 51; BRC2M added). REPLC, SKRT, BRMHD = Other.
- Site to range: the goal check's map (pru_goal_classes.py lines 20-30). 2-Wheel, 3-Wheel, BRC2 and First Ride stand at their range; ARC and Other stand at "ARC and Other", as on the planner (J21R).
- Students, sales $ (Fees) and classes by month (week-ending date), range and class: from Demand Analysis, cancelled classes out, their fees kept (job 17).
- Cost: 2026 Actual cost is the planner's 2026 cost by range (COGS tab, the books). 2027 Actual cost is the 2027B cost per class by range times the actual classes, until the books close each month. GP $ = sales less cost; GP % = GP / sales.
- His answers 2026-12-15: Q15 "Books for 2026, rates for 2027 (Recommended)" (the cost line above); Q16 "'Other' under ARC and Other (Recommended)" (REPLC, SKRT, BRMHD).
- Tabs: Students and Classes, Prices (sales / students), 2027 Goals (sales, cost, GP $ and %, classes, students by range), Cost of goods sold, Coaches (job 17's tab, plus a year filter). Read-only.
- 2026-12-16 12:39 - his Q33: "transfer to second account Angie". Round 2 handed to Angie second account by checkpoint 2026-12-16 12-39 (Angie Checkpoint folder).
- 2026-12-16 12:55 - Angie second account: his Q34-Q37 (GOAL.md). LAWYER round 2 repair built: job16 3ac9b54a.html (3ac9b54a86e02731f2332e467b24026d, 154,639 B), bench 2026-12-16 PRU job 16 round 2 - ANGIE-HOME-a68be4b0. Own tests 1-13 PASS, round 2 points 1-9 PASS (OWN TESTS LAWYER r2.md). Next: blind check, then LAWYER round 2. The live page stays 31c363c5.
- 2026-12-16 13:13 - Angie second account: blind check of 3ac9b54a FAIL, 3 wording findings, no wrong figure (CHECKER LAWYER r2 FINDINGS.md). His Q38 "Fix 3, go to LAWYER (Recommended)". Built job16 38f11435.html (38f114357e23efa3ce716a9e00da7ce6, 155,244 B); own tests 1-13 PASS, round 2 points 1-9 PASS with the new checks, which FAIL on 3ac9b54a (OWN TESTS LAWYER r2b - *.txt). Next: LAWYER round 2 (CHECK REQUEST r2.md). The live page stays 31c363c5.
