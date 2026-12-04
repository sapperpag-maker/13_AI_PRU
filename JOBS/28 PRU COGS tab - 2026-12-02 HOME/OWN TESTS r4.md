# Job 28, my own tests, round 4 (2026-12-04). Not a verdict.

Page: `C:\AI_Building\AI_PRU\JOBS\28 PRU COGS tab - 2026-12-02 HOME\job28 b2174f0d.html`, 244,287 bytes, md5 b2174f0dae0e125040d2c0dba35b8baf, built by `build_j28.py` from job27 0d7e6227.html. It repairs the round-2 checker's F1 and F2 (`CHECKER FINDINGS r2.md`), on his Q24 "Fix both, check again (Recommended)", the third round allowed under R-1916.

| Finding | Repair |
|---|---|
| F1. Storage Nov-Dec shown as nothing | Manassas Mall $650 in all 12 months, $7,800 for the year, as posted in GL 78511-30. The build now checks all 12 months are $650 plus whole $375 weekends (Nov 2,150, Dec 1,775). The card has no actual/forecast row, and its note says all 12 months are posted. |
| F2. Manassas Mall's ARC class not counted | "All classes" counts every class at the range, ARC included: Manassas Mall 78 classes and 769 students. Rent per class is $280.45, cost per BRC class $1,330.98 and cost per BRC student $126.35. The note now says "BRC2, First Ride and ARC included". No other range had an ARC class Jan-Oct (the page's 2026 data block). |

| Test | Result | How |
|---|---|---|
| 2. Each month = the Book | PASS | cogsData(): 0 fails, all 12 months |
| 4. Other tabs equal job27 | PASS | same four text hashes in both pages, on 127.0.0.1:8829 with storage cleared |
| 1, 3, 5 | unchanged | the GL data, the range detail and the 2027B code are untouched |

Found in this round: a shell line I sent carried a bare `python -` and a here-document. It hung and was stopped. It changed no file (build_j28.py was unchanged after it), and the edits were then made with the file tool.
Superseded: job28 f8bfb6c0.html (round 3).
