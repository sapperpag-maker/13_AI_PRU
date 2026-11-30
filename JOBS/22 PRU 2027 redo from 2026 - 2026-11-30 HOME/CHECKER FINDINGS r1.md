# Blind checker, round 1: findings, copied word for word from its hand-back (2026-11-30)

The app refused the checker's own FINDINGS.md ("Subagents should return findings as text"), so Angie copied its report here unchanged. Its programs are in C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job22 blind check - CHECKER-HOME-W30\.

VERDICT: REACHES GOAL — no FAIL items.

1. Build md5 verified (E8334CD1…3081C, 207,106 bytes); served copy on localhost:8822 same SHA-256.
2. 2027 classes: own programs recomputed every unit×month from out_2026 → 26 units × 12 months all match page (0 faults); total 553 = 4,22,63,61,82,63,71,49,51,46,26,15 (549 before holidays). Weekend counts mine = GOAL 2b for 2026 and 2027. Thanksgiving-Saturday (28 Nov 2026) count from "Sergio 2026" (allowed columns only, 523 live classes): 2 = Manassas Mall 2-Wheel 1, Newport News 2-Wheel 1.
3. spc = 2026 students/classes in every unit-month with classes; price = {}.
4. All 24 2026 site|type pairs have a planner unit.
5. Diff vs job21 TEST4: byte-identical outside PLAN0 and src-extra JSON; inside, only PLAN0 unitMonths+spc changed and 5 r3.units entries added (all months 0).
6. Download for Rick: 2027 classes 553; 2027 sales 1,797,130.21 = Summary "Sales"; 2026 rows (860) hash-match out_2026; 2026 byMonth 12 rows identical.
7. No page console error; class-code scan 0 (1,813 scanned).
8. Planted 2 one-cell faults (Clarksburg Jul +1, Newport News Nov +1) → both flagged FAIL.

Notes (not failures): Clarksburg largest-remainder tie (Mar vs Jul) — goal silent on tie-break; earlier-month on both sides, only that reproduces GOAL's month list. Download gross_profit = revenue − cost_of_sale (not P&L GP) — same in 2026 rows, inherited from job 21. 2026 rows compared to out_2026 rather than a job21-page download (that page not served). Builder's run_2027_TEST3.txt agrees (523 → 553, same 5 missing units added).

My mistakes: harness refused FINDINGS.md ("Subagents should return findings as text") — file not written; scripts are in the CHECKER-HOME-W30 bench. A fetch of job21 TEST4.html on localhost:8822 404'd and logged the only console error; after reload the page itself made no failed request.
