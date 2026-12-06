# PLAN - job 29, the weekly audit at Angie's desk (2026-12-06, HOME)

His order, verbatim, typed in the Conductor's chat 2026-12-06: "I want each desk to perform the weekly audit". Full auto; spend measured, no cap (his answer 5 in the Conductor's chat). This plan goes to the Conductor for its start word before step 1 runs.

## Steps

1. Rules asks (the weekly-audit skill's STEP 0): `rulebook.py get --who All --job All --moment "before building"` and `rulebook.py get --who All --act build --what All --moment "before building"`, read on screen.
2. Run `py -3.12 -B "C:\AI_Building\AI_HQ\04 Tools\Tools\weekly_audit_numbers.py" --today 2026-12-06 --days 7 --out "C:\AI_Building\AI_Brain\Deliverables\reports\Weekly-audit reports\2026-12-06 numbers - Angie.json"` (up to 10 minutes; last line must be `RESULT: COUNTED`). START WORD given by the Conductor 2026-12-06 with one correction, approved in Sergio's place, his to strike: the four "- Angie" files go to the Brain's Weekly-audit reports folder as the skill orders, a write-boundary exception for those four files only, the same every desk got today.
3. Last week's report: `C:\AI_Building\AI_Brain\Deliverables\reports\Weekly-audit reports\2026-11-29 weekly audit.md` (newest date among the three name patterns, listed this session, read only).
4. Invoke `weekly-audit-his-words`, then `weekly-audit-recap`, then `weekly-audit-setup`, each handed what the skill names; check each answer's shape; a missing or wrong answer stops the job.
5. Write `2026-12-06 weekly audit - Angie.md` (Summary, This week, His words, Setup checks, Pictures), the desk's name in the report's own title and header too (his order, relayed by the Conductor 2026-12-06: "each desk adds teh name to their report") and the two pictures (`2026-12-06 today - Angie.png`, `2026-12-06 recommended - Angie.png`; the Conductor's naming, approved in his place 2026-12-06, so nine desks do not overwrite one another) by headless Chrome from a bench folder (`C:\AI_Building\AI_MISC\06 Benches\2026-12-06 Weekly audit job 29 - ANGIE-HOME-8da50e18\`); if the picture print fails, the Mermaid text goes in the report and the report says so.
6. Run `weekly_audit_scan.py` on the report and on numbers.json until both end `RESULT: CLEAN`; `FAILED` stops the job.
7. Commit the four files in AI_PRU by named paths. No push: every push is left to BIG (R-0288).
8. Send Sergio the report in this chat, path from `C:\`, and say "written": he alone accepts. Board line with spend to the Conductor at close.

## Where this run departs from the weekly-audit skill as written, each a finding

1. SUPERSEDED by the start word: the four "- Angie" files go to the Brain's Weekly-audit reports folder after all, on the Conductor's exception approved in Sergio's place (those four files only; the "- Angie" names keep nine desks from overwriting one another). The commit of those four runs in AI_Brain's checkout by named paths; PLAN.md and GOAL.md commit in AI_PRU. Was: the four files go to this job folder instead.
2. The skill's step 8 pushes and reads the remote back. R-0288 leaves every push to BIG. I commit by named paths and leave the push.
3. The skill's step 9 sends the report straight to him; R-1809 holds reports until LAWYER's check. His order and the skill's own step stand above the rule here (R-0185); named in the report so he sees the tension.
4. Sergio's order relayed by the Conductor ("review past logs from the last weekly audit they performed if ever"): this desk has never performed one (searched AI_PRU and my checkpoints folder for "weekly audit"/"weekly-audit"; only today's log line). That step is empty.

## What ends the run

The four files on disk and committed; scans CLEAN; report sent to him; board line with spend to the Conductor. Any `STOPPED:` line ends it early and goes to the Conductor.
