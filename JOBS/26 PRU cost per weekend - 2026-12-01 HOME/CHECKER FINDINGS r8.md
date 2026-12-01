# Job 26 - blind checker r8 on job26 2476a0eb.html (2026-12-01)

Checker: a fresh blind Opus agent. Its record: C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 blind check r8 - ANGIE-HOME-W30b-C26R8\PROGRESS.md (md5 f80d613d3edd8126f167eb88c94025fa). Piece md5 2476a0eb1b5b701575891b5bd77a06a5; GOAL.md md5 b8c05589b1695cdf40412ec4a6114963.

**Verdict: FAIL, 3 findings, all wording not updated for Q86.** Every figure it re-derived is right. This is the fourth failed check on job 26 (r1, r3, r6, r8), so it goes to Sergio (R-1916).

## Findings
1. **Note on the 2027 Goals tab, under the range tables.** It says "Classes typed in or out move sales, not the year's cost." Since Q86, a class typed above 2026 adds coach cost. The same note also says extra classes add cost, so it contradicts itself.
2. **Range cards.** Each says "2027B: $X × N weekends". For the 4 ranges with extra classes, that product is below the cost in the table under the card. The gap is the extra-class cost:
   - Virginia Beach: 5,374.50
   - Clarksburg: 5,508.00
   - Woodbridge: 1,857.33
   - Fairfax: 1,192.97
3. **Download my edits, sheet "2027 Goals", row 3.** Its note says coach cost and rent are "2026 cost per weekend x its 2027 weekends". That is false for the same 4 ranges.

## What passed (re-derived)
- The cost per class of all 9 ranges.
- 21 extra classes, costing 13,932.79, each in the month its class sits; 108 range-month cells checked.
- Coaches 427,898.11; rent 165,511.13; sales 1,715,583.50; the Loss Damage Waiver row at 4.7098%.
- Gross profit 1,122,174.26: 65.4% in 2027, against 64.7% in 2026.
- Students 4,564, all whole.
- Salaries equal the book.
- 10 typing trials, the weekend test, ARC and Dirt Bike whole.
- 4 of 4 planted faults caught; class codes 0.

## Risks
- An extra class lands by month surplus, not where it was typed.
- A First Ride extra class costs the range's average coach cost per class (Woodbridge +990 sales against +928.66 coach), so it lowers that range's margin.
- In 5 ranges, the checker's own count of 2026 classes is 1 off the page's: no-show, refund and rescheduled rows, and the December rule.
