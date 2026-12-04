FAIL

# Job 28, blind check round 1 (2026-12-03), recorded by Angie from the checker's hand-back

The tool refused to let the checker write FINDINGS.md and TIEOUT.md itself ("Subagents should return findings as text"). These are its words, copied here; its bench, with PROGRESS.md, tieout.csv (692 lines) and its programs, is C:\AI_Building\AI_MISC\06 Benches\2026-12-03 PRU job 28 blind check - ANGIE-HOME-6ee23baf.

Page: job28 2b3e6d04.html, md5 2b3e6d0411b2899b7f854b0d8bbda189. Skills invoked 22:35: office-review-adversarially, pru-figures-tie-out.
Sources (md5): weekly GL 7a47228ebb3dc97ed858ef9fc2e9da32; PL PRU 10-26.csv 3337860a5b203b91ae9ac96cb70ec4c6; Book round 24 3819079beb934774c2fb10118372c1db; V3 log 37c427cf4078f449459b532e4d8e9377; class data 281b22390a296bebefd949fb31c816ba.

## Tie-out: FAIL
691 figures: 688 TIED, 0 OFF, 3 NO SOURCE (storage Woodbridge, Clarksburg, total). A planted run of 2 changes flagged both. tie_out.py: 7 Book cells TIED (T124, U124, T125, U125, Y124, Y125, Y126); 2 GL rows ERROR "GL header not as expected" (weekly GL has 8 columns, the program expects 9); recomputed by gl_derive.py: rent 147,260.65 shows 147,261; LDW 6,688.54 shows 6,689.

## Goal tests 1-5: all pass
1. Each actual month, group and range = its GL accounts to the cent; 52 accounts = the map's October YTD.
2. Cost of sales and rent = Book PRU P&L rows 124 and 125, all 12 months; year 586,516.45.
3. Range rows + not placed + LDW + forecast = each group, every month.
4. Other four tabs, 25 views, same text in job28 and job27.
5. 2027B coach and rent = planner rows 16 and 17 and the 2027 Goals tab (apart from rounding parts).
Below COGS: 72210 12,000.00; 72300 19,780.00; 72200 7,297.50 (the 72200-30 part of MANUAL JE "SC - Payroll").

## Findings
1. Storage: two of three rows have no source in the V3 log. Its one storage cell is "26 Rent Schedule" D19, "Storage $650", in the Manassas Mall block. Woodbridge $2,500 and Clarksburg $1,800 come from the page's own rate table (EXTRA.r3). Manassas Mall's $7,800 assumes $650 is monthly; the sheet does not say.
2. "Storage is inside the rent above" is false for Woodbridge and Clarksburg: 78511-30 carries $650 a month, but every month of 78502-30 is a multiple of $925 and of 78518-30 a multiple of $715; 78545-30 holds $3,000 Jan-Oct, under the $3,583 those fees would need.
3. Storage is not shown by month (goal items 1 and 3); only "Storage a year".
4. Coach cost not shown by course though the GL splits it (660xx Two Wheel, 661xx Three Wheel, 662xx ARC, 66300 BRC2, 66400 HD Academy); goal item 3 asks "where a source allows it".
5. Cost per class mixes groups: class counts include BRC2 and First Ride, but BRC2 pay (66300, $7,893.50) is out of the cost; Manassas Mall's cost includes ARC pay ($580, 66201) but its ARC class is not counted.
6. 2 Virginia Beach classes over 6 students with no coach named are dropped without a word (183 + 231 = 414 of 416).
7. Sources line: the cost-per-class classes/students file (src-2026, "Rick's 2026 detail by site") not named; class data named only by md5 281b2239, no file or sheet, while the rest of the page names another class data file (3b6c9682); storage source wrong for two rows.
8. Coach-related pay card: Nov and Dec headed "forecast" over "–", though its note says "not forecast".

Risks, not fails: R1 66009-30 "Manassas High Schools" placed on Manassas GMU ($21,025); Rick's word would settle it. R2 the Book's Nov-Dec forecast method not checked.

Not checked: Book Nov-Dec forecast method; whether Woodbridge or Clarksburg storage sits in another account; 2027B correctness beyond equality with the planner; EXTRA.r3 against its own source; download, saved copy, xlsx export; looks and mobile.

Checker's own mistakes (its words, short): a shell heredoc made an empty hdr_read.py; cd_probe.py printed sample values of the class data's DOB and DL # columns to its console (not written to a file or passed on); one GL Description line printed (account 20000, no person, not payroll). Background server on 8831 stopped and port checked free.
