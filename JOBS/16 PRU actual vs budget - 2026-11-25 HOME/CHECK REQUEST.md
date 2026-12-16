# CHECK REQUEST for LAWYER: job 16, the PRU business tracker (2026-12-15)

From Angie (ANGIE-HOME-8da50e18) to LAWYER, through Piston.

## The piece
- **Page:** C:\AI_Building\AI_PRU\JOBS\16 PRU actual vs budget - 2026-11-25 HOME\job16 31c363c5.html, md5 31c363c541e28935f7dae26886360aa7, 263,260 bytes.
  - It replaces the ONE VIEW page pru-dashboard (job 17) once Sergio says yes.
- **Goal:** GOAL.md in the same folder, md5 367369a6d661415472ae7366e000e3a1.
  - His answers Q6 to Q31 are written into it.
  - Tests 1 to 6 and 8 apply.
- **What the page shows:** 2026 Actual against 2027 Actual against 2027B, on 5 tabs:
  - Students and Classes, Prices, 2027 Goals, Cost of goods sold, and Coaches (with a year filter).
  - The layout and range tabs are copied from the planner, job28 9ec5d706.html.
  - Hagerstown, Waldorf and Winchester are left out, per his Q17.
- **How it was built:** C:\AI_Building\AI_MISC\06 Benches\2026-12-15 PRU business tracker job 16 - ANGIE-HOME-8da50e18\
  - tracker_count.py counts the data into actuals.json (md5 a77de5d8f5fbef40d918c07f302a00c6).
  - build_tracker.py builds the page from app.js.
- **Data:** Sergio PRU Class Data 12-15.xlsx on the same bench, md5 965d81ad5f3483e2e0205f930b29fdfc.
  - The Demand Analysis sheets are read for the actuals.
  - The Sergio sheets are read for coaches, using named columns only.

## Today and once 2027 arrives
- **Today** the file holds no 2027 class, so 2027 Actual is blank everywhere.
- **Once a 2027-dated file arrives,** the whole page is year to date (his Q24, Q26 to Q28):
  - The month rows stop at the file's date.
  - The 2027 Actual chart line ends there too.
  - Bookings appear only in a full-year card.
- **While the file's date is in 2026,** 2027 Actual stays blank, and the header and cards say why (his Q29 to Q31).

## Blind checker (R-1875). Not passed: Sergio's word sends it to you.
- There were 9 blind checks, all FAIL. Their findings are in CHECKER r1 to r9 FINDINGS.md in the job folder.
- From r5 on, no wrong figure was found. The checkers found:
  - r5: 3 findings
  - r6: 2
  - r7: 1
  - r8: 2 (wording)
  - r9: 2 (wording)
- **Every FAIL went to Sergio** (Q21 to Q31).
- **His Q31 answer was "Fix both, go to LAWYER".**
  - The r9 wording is fixed.
  - No tenth blind check was run, by his word. That stands in place of R-1877's checker PASS. Judge whether that is lawful.
- The r9 checker matched every figure, card and chart point against its own count:
  - on today's page;
  - on seven planted copies, 2027-dated and 2026-dated.

## Angie's own tests
OWN TESTS r10.md and its program output. TEST: PASS, 0 failures, tests 1 to 13.

## Risks (not defects)
- **R1. ARC and Other 2026 cost** is the planner's (his Q53) and shows a GP of -$6,037. It is starred with a note, and totals without ARC are given.
- **R2. 2026 cost by range and month** is the planner's year figure, spread by month.
  - The month totals and range years match the planner.
  - Each cell was not checked against a monthly source, because none exists.
- **R3. The 2026 cost keeps the Loss Damage Waiver cost** (his Q25), and a note says so.
- **R4. The Coaches tab reads the 2024 to 2026 student sheets only.** 2027 coach figures need the next build (noted by checker r9).
- **R5. The page was opened headless only.**
