FAIL

# Job 28, blind check of the repair after LAWYER round 1 (2026-12-04), recorded by Angie from the checker's hand-back

Page job28 0ca0a96e.html (md5 0ca0a96ecc127eb1a3b9e65d076ad139). Bench: C:\AI_Building\AI_MISC\06 Benches\2026-12-04 PRU job 28 blind check r5 - ANGIE-HOME-6ee23baf (EXPECTATIONS.md 08:42 before the piece; r1-r7 programs; hidden.json). Skills invoked: office-review-adversarially, pru-figures-tie-out. The piece's 5th failed check; the plan says stop and ask Sergio.

LAWYER round 1: finding 1 (lines miss total) FIXED, 52 rows and 116 columns, 0 fails. Finding 2 (hidden numbers) PARTLY FIXED: the 14 Nov-Dec numbers are gone, 143 others remain.
Tie-out: 379 tied within $3; 0 off the $3 limit; Book years match (586,516; 421,005; 165,511); largest nudge $1.25.

## Findings
1. Card 1 does not follow Q28 "Nudge the biggest month". COGS: months add to 586,518 against 586,516; the page takes $1 off May and $1 off Aug, where the rule takes $2 off May (Book Aug 67,970.74 should print $67,971). Rent: gap -1, the page takes it off Aug ($19,471; Book 19,471.95), not May ($20,107 should be $20,106). Knock-on: Range rent Aug $19,471; Woodbridge rent Aug $4,624 against GL 4,625.00.
2. The new whole-dollar note is untrue in places. "Each total is the Book's, rounded": COGS Aug and Rent Aug are not. "The largest line moves": in 4 cells a smaller line moved (COGS Aug; coach May Manassas Mall and Newport News, not Woodbridge; coach Jun Manassas GMU, not Manassas Mall). It does not say a line's Year is the sum of its printed months (Rent forecast Year $18,251; Book Nov+Dec 18,250.48).
3. 143 numbers in src-cogs that no reader can see: 123 non-zero monthly values in course and unplaced (the tab prints only their Jan-Oct sums), and 20 zeros in the Hagerstown and Waldorf coach rows. List: hidden.json.
4. The 2027B note says "the planner's own, as on 2027 Goals", but 6 figures print differently from the 2027 Goals tab: coach Mar $49,574/$49,575, Nov $17,588/$17,587, Dec $11,145/$11,146; rent May $24,582/$24,583, Jul $21,953/$21,954; Manassas Mall coach $76,826/$76,825. Years agree.

Risks: R1 the page stops only past a $12 gap; the plan's limit is $3 (planted +$5 and +$8 rendered silently, spread onto untouched lines). R2 nudges land on whole-dollar GL figures (Woodbridge rent year $31,449 against 31,450.00). R3 72200 tied to the MANUAL JE journal only.

Not checked: class data, V3 log, other tabs' non-default views, 2027B outside the page, the Book's forecast method.
Checker's mistakes: a first injection point inside a JS string (fixed before use); 72200 first tied to the wrong journal (traced); two inline python -c reads.
