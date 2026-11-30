# Blind checker, round 2: findings, copied word for word from its hand-back (2026-11-30)

The app refuses a checker's own findings file, so Angie copied its report here unchanged. Its programs are in C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job22 blind check r2 - CHECKER-HOME-W30B\.

Blind check r2 — job 22 TEST4. Page verified first: md5 e1d1cc463629bcee322aa91ce07d5157, 207,444 bytes. Programs: C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job22 blind check r2 - CHECKER-HOME-W30B\ (check_r2.py, plant_r2.py, planted_r2.html).
1. PASS — unitMonths all whole (0 faults); by month 4,22,63,61,82,63,71,49,51,46,26,15 = 553; every unit-month equals TEST3's unitMonths (0 differences).
2. PASS — 182 unit-months with classes checked, 0 mismatches: spc×c whole within 1e-9 and equal to round-half-up(2026 students/2026 classes × c), computed in exact fractions from out_2026_TEST4.json. No unit-month has 2027 classes with zero 2026 classes; every c=0 month has spc null/absent.
3. PASS — PLAN0 keys other than spc identical to TEST3; page outside PLAN0 byte-identical to TEST3.
4. Total 2027 students = 4,589 (summed from page and recomputed from source; matches builder's 4,589, checked only after).
5. PASS — planted copy (ARC Apr spc raised by one student) flagged by check 2 ("ARC Apr students 6 expected 5"), RESULT FAIL, total 4,590.
VERDICT: REACHES GOAL (GOAL item 3: whole students and classes per range, type and month).
Limits: did not reread run_2027_*.txt / CHECK REQUEST*.md; did not open the class workbook. Outputs name only site|type keys, no class codes. Check 3 is an exact TEST3 comparison plus PLAN0 key diff — it does not re-verify goal items 4–6, which the earlier round covered.
Mistakes: none known.
