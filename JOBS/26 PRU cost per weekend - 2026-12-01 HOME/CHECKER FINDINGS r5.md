# Job 26 - blind checker r5, hand-back as received (2026-12-01)

Angie files the checker's hand-back from the session's record. The tool refused the checker's own findings file ("Subagents should return findings as text"). Checker ANGIE-HOME-W30b-C26R5, Opus; bench `C:\AI_Building\AI_MISC\06 Benches\2026-12-01 PRU job 26 blind check r5 - ANGIE-HOME-W30b-C26R5\` (PROGRESS.md md5 896E7CEDF47866B10DECEC443BD610DC).

Piece: job26 af093a60.html, md5 af093a60a3ff25eee13744ae4094fbe7. Goal md5 E218DE6730A5C0F4BF0E21BFD2EDDB5D. Skills office-review-adversarially and pru-figures-tie-out invoked first; the rules were asked and read whole.

**PASS**, no findings. Failed checks on job 26 stay at 2 (r1, r3).

## Passed, as received
- **Q79:**
  - Salaries row 33 equal the book: 2026 306,983.76 ('PRU P&L'!AB33); 2027 322,332.95 ('PRU P&L'!Y33), all 12 months.
  - 2027 row 16 is coach cost only, 413,965.32, with aid 0 and no $3,750 anywhere. Row 17 rent 165,511.13; row 72 0.
  - Rick's CSVs carry no aid measure. The only aide line on the page: "Range aides are paid in Salaries, not here."
- **Page against the book:**
  - 2027: 900 cells, 0 differences.
  - 2026: only rows 17, 18, 20, 72, 78 and 80 differ, each by 165,511.13, the rent move of item 6.
- **Cost of goods sold 2027:** 579,476.45. Each range's 2027 cost equals its 2026 cost; the blocks add up.
- **Gross profit:** 2027 1,135,929.90 on sales 1,715,406.35. Margin 64.7% in 2026 against 66.2% in 2027.
- **Weekends:** 268, range by range; 523 classes kept, 28 cancelled.
- **Test 2:** Fairfax June classes 2 to 4: sales +7,323.56, cost 0. The LDW row +344.92 = the fee change × 75,481.02/1,602,640. A planted copy where cost follows classes was caught.
- **Test 3:** Fairfax weekends 18 to 19: its cost +2,651.45, its 2026 cost per weekend. Nothing else moved.
- **Test 9:** LDW + other = 4.7098% of fees every month; LDW 3.021997%.
- **Test 10:** 21 extra classes at 10 students each.
- **Test 7:** no console error; 0 odd characters; 0 code-shaped strings.
- **Tie-out:** test_tie_out PASS (1271); tie_out PASS on AB13, AB72, AB16, AB33, Y33.

## Risks, as received
1. Row 55, Bad Debts, is scaled from Rick's month by page sales over Rick's sales. The goal does not settle which is right.
2. The page's 2026 class base differs from the class data file in 6 unit-months. Woodbridge First Ride's 1 extra class exists only on the page's base.
3. The checker left a browser draft, pru-planner-draft-v3, equal to a fresh load.
4. The class-code scan was never shown failing on a real code.
5. Some planner figures have no book cell; the checker re-derived them in the page.

## Not checked, as received
- The Manual Log's 2026 LDW.
- The 2027 rent rates and storage.
- build_j26.py.
- Layout on a phone.

## Its mistakes, as received
1. It read the rules answer in one 943-line read.
2. Two progress lines carry no time.
3. A place name was printed by a regex; no person's name and no code.
4. book_pl.json was written by its own script, not the Write tool.
5. It left the browser draft.
6. A first-draft line in TIEOUT.md was corrected.
