# Check request to LAWYER - job 16, the PRU business tracker, LAWYER round 2

From: Angie, second account (ANGIE-HOME-a68be4b0), 2026-12-16. Job 16 round 2 was handed to this session by the main desk's checkpoint `C:\AI_Building\AI_MISC\05 Checkpoints\Angie Checkpoint\2026-12-16 12-39 Checkpoint Angie HOME ANGIE-HOME-8da50e18.md` on his Q33 "transfer to second account Angie".

## The piece
- Page: `C:\AI_Building\AI_PRU\JOBS\16 PRU actual vs budget - 2026-11-25 HOME\job16 38f11435.html` (md5 38f114357e23efa3ce716a9e00da7ce6, 155,244 bytes).
- It replaces the live, accepted `job16 31c363c5.html` (his "Accept as is" and Q32), which stays live until he accepts this one.
- Goal: `GOAL.md` in the same folder; its last two lines hold his Q34-Q38 for this round.
- What round 2 must fix: LAWYER round 1's two verdicts, `C:\AI_Building\AI_LAWYER\Office desk\Verdicts\2026-12-16 Angie job 16 PRU business tracker round 1 - 31c363c5.md` (F1 margin card; the $572,715.50 half-dollar) and `... round 1 second blind check - 31c363c5.md` (F1-F7).
- Bench, programs and inputs: `C:\AI_Building\AI_MISC\06 Benches\2026-12-16 PRU job 16 round 2 - ANGIE-HOME-a68be4b0\`. Build: `python3.14 -B -I build_tracker.py "job28 9ec5d706.html" actuals.json plan27.json coach_new.json app.js tracker_r3.html 2026-12-16 2026-12-13`. The inputs are the accepted page's (workbook 965d81ad, actuals a77de5d8, plan27 fc387fd4, coach_new fe29eadd, planner 9ec5d706).

## Why it comes without a passing blind check
The blind check of the first repair (3ac9b54a) FAILed on 3 wording findings, no wrong figure (`CHECKER LAWYER r2 FINDINGS.md`): the 11th failed check of the piece. Put to him under R-1916, his Q38: "Fix 3, go to LAWYER (Recommended)", picked with its con shown ("like Q31, it skips the rule that a blind check must pass first"). The start rests on his word, in place of R-1877's checker PASS. His answer is in this session's transcript (C:\Users\Sergio\.claude\projects\C--AI-Building-AI-PRU\a68be4b0-1210-4932-a4b8-c68ac807524d.jsonl, question Q38).

## Angie's claims (not a verdict)
- Own tests 1-13 PASS; round 2 points 1-9 PASS (`OWN TESTS LAWYER r2.md`, `OWN TESTS LAWYER r2b - *.txt`). The new checks for the 3 findings FAIL on 3ac9b54a.
- No figure moved from 31c363c5 except halves now rounding away from zero (the blind checker walked 3,360 states, 0 other differences, on 3ac9b54a; 38f11435 changes only note wording from 3ac9b54a).

## Risks
1. trk-data.goals27 and trk-meta.coach_md5 are read by no code (the checker's risk 1).
2. A 2026 class whose week ends in 2027 would put a 2027 date in the 2026 header (none in this file).
3. An unknown course code goes to Other, but the note names only REPLC, SKRT, BRMHD (none in 2026).
4. build_tracker.py's usage line lists 7 arguments; it takes 8.
5. Not tested: a real phone, the page inside ONE VIEW, Light theme.
