# Job 28, my own tests, round 2 (2026-12-03). Not a verdict.

Page: `C:\AI_Building\AI_PRU\JOBS\28 PRU COGS tab - 2026-12-02 HOME\job28 c851b2bf.html`, 243,232 bytes, md5 c851b2bfe674a975c5bdf18e5a3a970a, built by `build_j28.py` (this folder) from job27 0d7e6227.html. It repairs the blind checker's findings 4 to 8 (`CHECKER FINDINGS r1.md`). Findings 1 to 3 (storage) wait on Rick: his Q22, "Ask Rick first"; asked through the Conductor on 2026-12-03.

| Finding | Repair |
|---|---|
| 4. Coach pay not shown by course | New card "Coach pay by range and course": Two Wheel BRC 660xx, Three Wheel BRC 661xx and ARC 662xx for each range, from each account's own name in Rick's map. BRC2, HD Academy, Other and Cancellations each get their own line. The build stops if a range's courses do not add up to its coach pay in any month. |
| 5. Cost per class mixed groups | BRC coach pay (Two and Three Wheel) is divided by 2-Wheel and 3-Wheel classes and students. Rent is divided by all classes and students. ARC pay and the pay that names no range are left out, and the note says so. |
| 6. 2 classes dropped | New column "2026: no coach named", with its total. |
| 7. Sources line | It now names the storage source (the planner's rate table; the V3 log holds Manassas Mall's figure only), job 21's out_2026_TEST4.json (md5 3e266bdf) for classes and students, and the class data file, sheet and columns, and says it is not the copy 2027 Goals uses (3b6c9682). |
| 8. "forecast" header | The coach-related pay card has no actual/forecast row; its note says Nov and Dec are not posted and not forecast. |

| Test | Result | How |
|---|---|---|
| 2. Each month = the Book | PASS | cogsData(): Cost of sales and Rent equal budget book rows 16 and 17, all 12 months; 0 fails |
| 3. Range detail adds to its group | PASS | 0 fails, all 12 months. Courses add to 356,871.25, plus 26,533.50 not placed = 383,404.75, the coach pay Jan-Oct |
| 4. Other tabs equal job27 | PASS | page text of Students and Classes, Prices, 2027 Goals and New initiatives, tab bar removed, hashed in both pages (served on 127.0.0.1:8829, storage cleared): 1d04da27a4e2, 97d8153506a8, 41ce8b13a9e7, fcb5ac379781, the same in both |
| 1 and 5 | unchanged from round 1 | data and 2027B code untouched |

Cost per BRC class, as shown: Fairfax $1,362.50; Woodbridge $1,471.57; Manassas Mall $1,334.63 (its BRC pay is $66,184, i.e. $66,763.75 less $580 ARC); Manassas GMU $633.11 the lowest. No console errors.
Superseded: job28 2b3e6d04.html (round 1).
