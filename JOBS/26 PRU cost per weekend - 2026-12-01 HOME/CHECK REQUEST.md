# CHECK REQUEST - job 26, coaches follow classes, rent follows weekends (2026-12-01, round 9)

From Angie (ANGIE-HOME-W30b) to LAWYER, through Piston. This replaces the round 5 request on job26 af093a60.html, which LAWYER passed and Sergio accepted (Q80). The page has changed since. The old request's text is kept in git, commit 8b65a55.

## What changed since af093a60, and why
Sergio's words, in Angie's chat (all in GOAL.md):
- LAWYER failed Rick's round 22 on part-students. Sergio's Q83 answer: "Whole in the plan (Recommended)". Every month's students are now whole.
- Checker r6 FAIL: typed ARC and Dirt Bike students were not whole, and a half class could be typed. Q84: "Fix both, then check (Recommended)".
- Asked why cost of goods sold fell while 21 more classes run. Q86: "Extra classes add coaches".
- Checker r8 FAIL: notes still said cost follows weekends. Q87: "rent follows weekends, coaches follow classes!". Each range's 2027 coaches = its 2026 coach cost per class × its 2027 classes; its rent = its 2026 rent per weekend × its weekends.

## What the page now shows, with nothing typed

| Line | 2026 (book) | 2027B |
|---|---|---|
| Sales | $1,660,571.02 | $1,715,583.50 |
| Coaches | $421,005.32 | $427,286.21 |
| Rent | $165,511.13 | $165,511.13 |
| Cost of goods sold | $586,516.45 | $592,797.34 |
| Gross profit | $1,074,054.57 (64.7%) | $1,122,786.16 (65.4%) |

The coaches rise by $6,280.89:

| Change | Amount |
|---|---|
| 21 extra classes | +$13,932.80 |
| Newport News, 1 class fewer | −$611.91 |
| HD, not offered in 2027 | −$6,850.00 |
| ARC, from $580 to 1 class at $390 | −$190.00 |

## Students against the accepted page (4,589 to 4,564, −25)
Traced from job22 to job25 to this page. The cause is job 23's Q36 (16 extras, not 26), then Q77 (extras at 10) and Q83 (whole students):

| Unit | job22 | job25 | This page |
|---|---|---|---|
| Clarksburg 2-Wheel | 445 | 407 | 430 |
| Virginia Beach 2-Wheel | 473 | 434 | 460 |
| Fairfax 2-Wheel | 348 | 348 | 347 |
| Woodbridge 2-Wheel | 554 | 554 | 553 |
| Woodbridge First Ride | 35 | 35 | 40 |

## The piece
- The page: C:\AI_Building\AI_PRU\JOBS\26 PRU cost per weekend - 2026-12-01 HOME\job26 cf1473d3.html, md5 cf1473d32858640ee419ada65bf7b2b6, 224,249 bytes.
- How it was built: from the accepted job25 dec4131e.html (his Q57), by C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 cost per weekend - ANGIE-HOME-W30b\prog\build_j26.py, which asserts its input md5.
- Its data:
  - Rick's round 19 book, C:\AI_Building\AI_Financials\04 Budget\2027\06 All companies and Consolidated\2026-12-01 r32 round 19 service - rick RICK-HOME-dfb37107\02 - 2027 P&L and Balance Sheet Budget.xlsx, md5 5dd00c6bb42f63a2931582f61711c905.
  - The class data, sheet Sergio 2026, md5 3b6c96821e3ed93f5d5c9a2ae2b7349b. Only Course Code, First Date, Site and Status were read.
- Goal: GOAL.md in this folder, md5 5e07cc93cbc2c858324fecb2ef89ba1d.
- Served at http://localhost:8826/TEST10.html (the bench's out\ folder; the checker found it byte-identical to the page).

## Blind checker (R-1875)
- r9 on cf1473d3: PASS, 0 findings, 3 planted faults caught. See CHECKER FINDINGS r9.md.
- Failed checks on this job: 4.
  - r1: 2 findings.
  - r3: 2 findings.
  - r6: 2 findings.
  - r8: 3 notes.
  - r6 went to Sergio as Q84 and r8 as Q87 (R-1916).

## Angie's own tests
OWN TESTS r9.md in this folder: a typed class moves coaches only, a typed weekend moves rent only, and the totals add. Tests r6 to r8 are beside it.

## Risks (not defects)
- R1. 2026 rent by range is an estimate: weekends × rate + storage, scaled to the book's one total.
- R2. The class data's split of 2026 classes by range differs by 1 from the page's in 5 ranges: Manassas Mall, Newport News, Stafford, Virginia Beach and Woodbridge (LAWYER's count; checker r9 named 4).
- R3. The Dirt Bike card still costs coaches per weekend, from Rick's inputs. Whether Q87 reaches it is Sergio's call.
- R4. Row 55, Bad Debts, follows Rick's monthly ratio.
- R5. Rick has the round 8 cost, not this one. He gets the round 9 figures with this request, marked not yet passed.
