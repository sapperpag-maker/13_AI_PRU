# Job 20: PRU 2026 classes by site and type, for Rick

Asked by Rick (04 Rick, RICK-HOME-dfb37107), relayed by Piston on 2026-11-29 as Rick's claim, on Sergio's 145 in Rick's chat, "Ask Angie first". For the Budget Book's PRU Classes page, 2026 (Prior) per-site cells.

- `PRU 2026 classes by site and type - for Rick.csv`: 9 sites x 5 types = 45 rows, each a 2026 class count.
- `build_classes_by_site_type.py`: the program that writes it and `TIE.txt`. It reads only Class Code, Course Code, First Date, Site and Status from the per-student export; no personal column.
- `TIE.txt`: each type and course code against the Course Summary Report in Class_Data.xlsx.

## Source and rule

- Source: `H:\Shared drives\PRU ANALYSIS\2027 Planner data\Sergio PRU Class Data.xlsx` (md5 73f114c28065272c8588767ce1b85312, saved 2026-11-25), sheet `Sergio 2026`, read from the bench copy in `C:\AI_Building\AI_MISC\06 Benches\2026-11-29 PRU 2026 classes by site and type - ANGIE-HOME-W29\data\`.
- One class = one Class Code. Counted if its First Date is on or before 2026-11-20 and at least one student has a course result (status I-* or COMPLETE). 11/20 is the date the summary and the "Classes For Each Site as of 11/20/26" table were pasted into Class_Data.xlsx; any cut-off from 11/15 to 11/20 gives the same counts.
- Left out: 22 classes after 11/20; 33 with no student result (cancelled or no-show only).

## The tie

3-Wheel 54, ARC 1, BRC2 15, Start/First Ride/IME 28: each ties to the summary, and so does every course code inside them.
2-Wheel 399 against 398: BRCE 346 against 345. **Gap of 1 BRCE class, not found.** Which site holds it is not known; no class was dropped to force the tie.

## Other sources read and why not used

- `Class_Data.xlsx` Demand Analysis sheets: 422 class rows, no Newport News sheet, no IME, ARC, BRC2P, BRCES, BRCR or BRCSA.
- `Class_Data.xlsx` "Classes For Each Site" (A74:B82): 448, by site only, no type, no Clarksburg; it equals those Demand sheets plus Newport News's 91 "posted".
- `Sergio PRU Class Data.xlsx` 2026 Demand Analysis: 569 rows; with no-student rows and after-12/20 out, 521, not 496.
