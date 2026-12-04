# Job 28, my own tests, round 8: LAWYER round 2 finding 1 (2026-12-04). Not a verdict.

Page: `C:\AI_Building\AI_PRU\JOBS\28 PRU COGS tab - 2026-12-02 HOME\job28 9ec5d706.html`, 248,658 bytes, md5 9ec5d70646eb5750ad942f32751e1ce5, built by `build_j28.py` from job27 0d7e6227.html.
His answer, LAWYER's question 30 (addendum to the round 2 verdict): "Fix it, then recheck (Recommended)".

## What changed (all of it)
- The Storage card's note no longer types $650, $925 and $715. $650.00 is read from the page's storage data (Manassas Mall, 78511). $925.00 and $715.00 are read from a new data key, "weekend". The build works these out from the GL as the greatest common divisor, in cents, of each account's Jan-Oct months (78502 Woodbridge, 78518 Clarksburg), and stops if they differ from the build's own check.
- The quoted text ("Storage $650") from the V3 log is replaced by "the storage line of the V3 log's 26 Rent Schedule".
- Nothing else: the diff against 4d085a0f is the one data key and that note.

## Tests
| Test | Result | How |
|---|---|---|
| Note reads the data | PASS | the note prints $650.00, $925.00, $715.00; with the data planted to 222 and 111 it prints $222.00 and $111.00 |
| Every table adds up | PASS | j28_addup_check.js: 51 row checks, 116 column checks, 0 fails |
| No other typed figure in the tab's printed text | PASS | the only $ amounts left in the tab's code ($650, $375) are code comments |
| Only the note and one data key changed | PASS | diff against job28 4d085a0f.html |
