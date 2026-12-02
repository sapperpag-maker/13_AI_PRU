PASS

# Tie-out - job27 a4d11e4f.html (md5 a4d11e4f4edccb5c7e8e5170fef583be), blind check r3

test_tie_out.py --bench: TESTS: PASS (1271). tie_out.py figures.csv --out tieout.csv: RESULT: PASS, 3 of 3 TIED.

| id | figure | shown | source | recomputed | difference |
|---|---|---|---|---|---|
| F01 | Prices tab, ARC row, Price (2027) | 199 | Class Data (md5 542d634b, 86,979 bytes), 2027 Projections!M20 | 199 | 0 |
| F02 | Download for Rick, ARC and Other, coach cost April (1 coach, 6 students) | 390 | same file, 2027 Projections!J20 | 390 | 0 |
| F03 | Download for Rick, ARC and Other, coach cost December (1 coach, 4 students) | 390 | same file, 2027 Projections!J20 | 390 | 0 |

No gl rows.

## Count figures, re-derived by program outside tie_out.py (kind count is not supported by it)

From the Manual Log (md5 37c427cf), sheet Master, by arc_master.py on this bench: 2026 ARC students 10 (April 6, December 4), classes 2, 2026 ARC sales $2,159 (April $1,393, December $766), Woodbridge ARC 0. All match the page.

## Misleading read

- Periods: 2026 is the Manual Log by class date, 2027B the plan; labels say so. Signs and units right.
- 2026 ARC sales $2,159 include the refunded row while 2026 ARC students (10) leave it out: as the goal orders ("sales stay $2,159 ... refund row included").
- Slip, no figure: the Prices note and the Sources footer state the class rule without the December 27 exception (CHECKER FINDINGS r3, S1).
- Risk, no figure: Class Data is named "not a source" in the job 03 SOURCE MAP section 7, yet it supplies F01 to F03 (same on the base).

## Not reached

Every other figure of the default view was not listed in figures.csv; those changed from the base were checked by full diff and re-derivation (CHECKER FINDINGS r3, items 1 to 9), the unchanged ones were not tied to source.
