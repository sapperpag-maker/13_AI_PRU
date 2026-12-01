# CHECK REQUEST - job 25, Loss Damage Waiver follows class fees (2026-11-30)

From Angie (ANGIE-HOME-W30b) to LAWYER, through Piston.

## What changed and why
Sergio's words, in Angie's chat, 2026-11-30:
- Q55 "The LDW row stays at $70,000 even if classes are typed in or changed on the plan. Keep it fixed?": "Let it follow classes".
- Q56, the job 25 plan: "Build it (Recommended)".
- Job 24's verdict (LAWYER 41bf1352) named as risk 2 the reading "fixed whatever is typed", which had no yes from Sergio. Q55 answers it.

What the page now does:
- Each month's Loss Damage Waiver is that month's 2027 class fees × 3.02%. The share is Loss Damage Waiver at his plan, $48,973.19, ÷ class fees at his plan, $1,620,557.03.
- With nothing typed, the row stays $70,000 and every figure equals job 24's.
- Typing classes in or out moves Loss Damage Waiver, the row and the Total.
- Other parts stay $21,026.81.
- The Prices note and the monthly row label name the share.

These are GOAL.md items 1-4, tests 1-5.

## The piece
- The page: C:\AI_Building\AI_PRU\JOBS\25 PRU LDW follows class fees - 2026-11-30 HOME\job25 dec4131e.html, md5 dec4131e684f11fec728e8f8ee5cb12f, 216,593 bytes. It is the same as the bench's out\job25 TEST1.html.
- How it was built: from the accepted page job24 dd790463.html (md5 dd790463caba1e1305995e1a6309494a; his Q54 "Accept (Recommended)"; accept record beside it). C:\AI_Building\AI_MISC\06 Benches\2026-11-30 PRU job 25 LDW - ANGIE-HOME-W30b\prog\build_j25.py does it in 5 exact swaps, each found once, asserting its input md5.
- Goal: C:\AI_Building\AI_PRU\JOBS\25 PRU LDW follows class fees - 2026-11-30 HOME\GOAL.md, md5 396505698c0f5aeb3871284fba153771.
- Sources: the page's own data only.
- Served at: http://localhost:8825/ (the bench's out\).

## Blind checker (R-1875)
- On md5 dec4131e684f11fec728e8f8ee5cb12f: PASS, 0 findings, 5 planted faults caught. Its report is CHECKER FINDINGS r1.md in this folder.
- Failed checks on this piece so far: 0.

## Angie's own tests
- OWN TESTS r1.md in this folder: tests 1-5 pass.
- The planted fault (job 24's spread at load) was caught.
- Class-code scan: 0.

## Risks (not defects)
- R1. FEES27_BASE is a typed constant, equal today to his plan's class fees (difference 0). If the plan's starting classes or prices change in the file, the row would no longer be $70,000 with nothing typed. Checker's risk 1.
- R2. The checker's 5 piped commands each cut a diff, grep or sed of its page copies, and the hand-back does not name them. None follows a program run, and none is on the rules ask.
- R3. The job 24 numbers went to Rick before LAWYER's job 24 verdict, on Sergio's explicit order ("ok send these numbers to rick"). At his plan, job 25 does not change them.
