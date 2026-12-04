# Job 28, my own tests, round 5 (2026-12-04). Not a verdict.

Page: `C:\AI_Building\AI_PRU\JOBS\28 PRU COGS tab - 2026-12-02 HOME\job28 452ac268.html`, 244,667 bytes, md5 452ac2682781cecf853cc5ff12edca76, built by `build_j28.py` from job27 0d7e6227.html. It repairs the round-3 checker's two wording findings (`CHECKER FINDINGS r3.md`), on his Q25 "Fix, short check, LAWYER (Recommended)". His Q26 "Keep drop-outs in (Recommended)" means the coach counts stay as they are.

| Finding | Repair |
|---|---|
| 1. 67700 named nowhere | The row now reads "Loss Damage Waiver cost (67700)" on both cards. The coach note names 67700. The sources line lists every account group: coach 660xx, 661xx, 662xx, 66300, 66400, 66450, 66600; LDW 67700; rent 785xx; coach-related pay 72200, 72210, 72300. |
| 2. 66009 placement credited to the map | The coach note now says the map names 66009 'Manassas High Schools', and that it is shown on Manassas GMU on Sergio's answer of 2026-12-03 (through Rick), the same site as its revenue account 46009. |

| Test | Result | How |
|---|---|---|
| Page loads, no errors | PASS | no console error on load (the error listed was from the earlier broken build) |
| 2. Each month = the Book | PASS | cogsData(): 0 fails |
| 4. Other tabs equal job27 | PASS | same four text hashes as rounds 2-4 |
| Only wording changed | by build | only the three text swaps above changed in build_j28.py; data and code untouched |

Found in this round: the first rebuild (job28 54483066.html) would not run. The new note's double quotes sat inside a double-quoted string. The page showed nothing, with "missing ) after argument list". Fixed with single quotes. That broken build was never saved, and I removed it from this folder. Removing it was my own call, and the rules ask for the trash instead.
Superseded: job28 b2174f0d.html (round 4).
