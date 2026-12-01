# Job 24 - blind checker r1, hand-back as received (2026-11-30)

The checker could not write FINDINGS.md: the app refused its Write ("Subagents should return findings as text, not write report files."). Angie copies its hand-back here, word for word, from the session's record. Its bench: `C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 24 blind check r1 - ANGIE-HOME-W30b-C\` (TIEOUT.md 16,041 B, md5 30e67e06ad0bbce540f900d0f7428143, first line FAIL).

Page checked: job24 72d97ad0.html (md5 72d97ad0b9f6c7fa6808e41a5060a0f3). The $70,000 row (GOAL item 9, page 446d635e) came after this check and is not covered by it.

---

PASS. Blind check r1 of job 24 (page job24 72d97ad0.html) against GOAL.md, tests 1 to 7. I found no wrong figure, count or state (R-1830). The tie-out separately came back FAIL, for reasons that predate job 24 or lie outside what the tie-out tool can reach. See finding 9.

FILES
- Bench: C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 24 blind check r1 - ANGIE-HOME-W30b-C\
- TIEOUT.md is on the bench: 16,041 B, md5 30e67e06ad0bbce540f900d0f7428143, first line FAIL. It sits beside figures.csv (11,759 B, md5 a3333ec831650e4b38addd77b33e297c) and tieout.csv (13,275 B, md5 b2ad6fd878cad7af47ccb32a4df07095).
- FINDINGS.md is NOT on disk. The harness refused my Write: "Subagents should return findings as text, not write report files." I did not work around that refusal. Its full content is the PASS, RESULTS, NOTES, RISKS and NOT CHECKED sections of this hand-back. TIEOUT.md was written by a program on the bench, make_tieout_md.py. Whether FINDINGS.md has to be written to disk is UNRESOLVED. If it does, Angie has to write it from this text.
- PROGRESS.md on the bench now has its last line, at 22:04:16 -05:00.

WHAT I READ
- The page: md5 72d97ad0b9f6c7fa6808e41a5060a0f3, 215,089 B.
- GOAL.md: md5 F8EC3C50C37E55468848DC8624800CCF, 5,823 B.
- The base job23 9ebfda00.html: md5 9ebfda007569248e223a6164ff53a5f3, 210,684 B.
- The budget workbook 02 - Consolidated SGP Budget light.xlsx: md5 173dff6d732a9c13bdb145c3b36442b9, 11,876,968 B. Sheet PRU-pl, rows 14, 16, 20 and 72, columns Y and AB. Read with openpyxl, read_only.
- The class data Sergio PRU Class Data 2026-11-30.xlsx, sheet Sergio 2026. I read only Class Code, Course, First Date, Site, Status and the three Instructor columns, and printed counts only. I did not record this file's md5 (UNRESOLVED).
- The served copies on localhost:8824.
- I opened none of the files the blind clause forbids.

RESULTS BY TEST (all from my own programs; none reuses the page's functions)
1. 2026's coach mix. I counted 408 2-Wheel classes with an I- or COMPLETE status: 202 with one coach, 201 with two, 5 with three. By site they equal the page's mix (COACHMIX26) at all 9 sites.
2. 2027 unit coach cost. All 600 unit-month cells equal to the cent, on the page and in the xlsx. Coach cost per class matches 9 of 9; for example Newport News 628.07 and Virginia Beach 632.50.
3. 2026 coach cost and rent by range.
   - Raw: coach 409,870.97, rent 162,133.33.
   - Scaled to the books: coach factor 1.044079, rent factor 1.016075.
   - The scaled ranges add to AB16 (427,937.70) and AB72 (164,739.64), within the 1 cent in note 2.
   - 576 range cells and 312 Months-panel cells checked: 0 faults.
4. 2026 gross profit. The rows add to 1,058,439.84, which equals AB14 − AB16 − AB72 and shows as $1,058,440. 2027B rows add to 1,083,054.15.
5. Margins and changes. All 143 Results cells and the card row match my rebuild at the shown rounding: 0 faults.
6. Sales, classes and students equal the base's. The page differs from the base only in:
   - the gross profit, margin and change columns;
   - 6 Prices lines that now name 2026's mix;
   - the Months panels' coach-cost cells.
   In the Rick files only 60 cost_of_sale and 60 gross_profit 2-Wheel 2027 lines changed. byMonth is identical.
7. Characters: 0 hits of "Ã", "Â" or "â€" across every tab, the 14 range tabs, 25 Months panels, the Rick files and the xlsx, and 0 in the copy served over http. The base served the same way shows 19, 15 and 71 hits, which proves the scan can find them. UTF-8 meta is present, and there were no console errors. Class codes: 0 of 1,813 found in 64 places; a planted one was caught.

CONTROLS. I planted 6 faults and all were caught. Counts are rebuild / check_all / check_months:

| Planted fault | rebuild | check_all | check_months |
|---|---|---|---|
| Rent left unscaled | 37 | 54 | 0 |
| Newport News mix [74,3] | 57 | 63 | 137 |
| Change +0.1 | 12 | 25 | 0 |
| "Ã" planted | 0 | 3 | 0 |
| DISC27 changed | 44 | 289 | 479 |
| One-coach rate changed | 124 | 150 | 466 |

The real page gives 0 / 0 / 0.

NOTES (none fails the page)
1. In the xlsx, the "Change (points)" cells are formatted 0.00"%", so a change of 0.63 points shows as "0.63%". Margins show 2 decimals in the xlsx against 1 on the page. A format slip; the stored values are right.
2. 1-cent rounding (R-1873/1874): the scaled ranges add to 427,937.69 against AB16 427,937.70, and 164,739.63 against AB72 164,739.64.
3. Rounding in 3 rows: Manassas Mall shows a change of +1.2 where its shown margins differ by 1.1; Fairfax GMU +0.2 against 0.3; Manassas GMU +5.1 against 5.2.
4. GOAL.md line 27 counts 433 classes (17/211/200/5). No count I can make matches it: all 441 give 17/213/206/5, and the 433 with a status give 16/210/202/5. This is in the goal's notes only (R-1926).
5. My 408 counted classes are 10 fewer than the page's 418 2026 2-Wheel classes. The 10 are booked or December-projected classes, so this is explained.

RISKS AND QUESTIONS FOR THE OWNER
6. Three Prices lines say "one or two, by month" without saying the two-coach months are at 2026's mix: Manassas GMU, Colonial Heights and Newport News.
7. ARC and Other shows a 2026 margin of 98.2%. HD has $22,135.50 of revenue and $6,850 of cost in src-2026, but HD gets rate 0, and only 1 ARC class is costed ($580).
8. The page's src-2026 already holds 2026 cost of sale by site. The estimate is higher at all 9 sites, for example Manassas GMU 21,025 against 30,539. Another 64,134 sits unassigned under "All". Q42 and Q43 chose the estimate.
9. Why TIEOUT is FAIL:
   - 155 rows have NO SOURCE: they are planner-computed figures with no workbook cell. I rebuilt every one of them myself.
   - 2 rows are OFF: 2027B sales shows $1,673,081 against PRU-pl!Y14 1,728,449.94, off by 55,368.94. This is unchanged from accepted job 23.
   - 2 rows TIED: 2026 sales against AB14.

NOT CHECKED
- The meta tag in the save() template copy.
- Editing scenarios such as a typed coach cost or a changed fill.
- The Students and Classes tab figure by figure; its text is identical to job 23's in 15 views.
- The tie-out skill's STEP 0 rules ask.

MY OWN MISTAKES
1. I did not run the tie-out skill's STEP 0 rules ask (--who ANGIE --act review --what budget).
2. The rules asks given in the launch were refused, so I asked substitutes: --act review --what budget, and --who Angie --act build --what budget.
3. Harness faults, all fixed before any verdict:
   - the probe was first injected inside the page's script text;
   - the plan-state regex first took the save() template's copy;
   - my first 2027 rebuild ignored PLAN0's typed months.
4. I used inline python -c once, to read tieout.csv's header (a read, not a write).
5. I did not record the md5 of the class-data file.

Token count: UNRESOLVED. Background shells: NONE STARTED. I committed and pushed nothing, and sent no messages.
