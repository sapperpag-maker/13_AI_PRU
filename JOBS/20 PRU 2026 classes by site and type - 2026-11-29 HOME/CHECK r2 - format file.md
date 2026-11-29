# CHECK r2 - format file (blind checker, 2026-11-29)

## STEP 3 r2 blind

Written before reading the detail CSV or notes.md. Same rule as r1: one Class Code is one class, counted if First Date <= 2026-11-20 and at least one student has status I-* or COMPLETE. IME is its own type. Program: `r2a.py` in the checker's scratchpad folder `checker` (session 8529ccc7). Result: 169 non-zero class_type x site x month cells, 497 classes in all. Months are those of First Date (2026). Cells not listed are 0.

|class_type|site|month|classes|
|---|---|---|---|
|2-Wheel|Clarksburg|2|2|
|2-Wheel|Clarksburg|3|5|
|2-Wheel|Clarksburg|4|4|
|2-Wheel|Clarksburg|5|8|
|2-Wheel|Clarksburg|6|7|
|2-Wheel|Clarksburg|7|5|
|2-Wheel|Clarksburg|8|5|
|2-Wheel|Clarksburg|9|3|
|2-Wheel|Clarksburg|10|3|
|2-Wheel|Clarksburg|11|2|
|2-Wheel|Colonial Heights|3|5|
|2-Wheel|Colonial Heights|4|4|
|2-Wheel|Colonial Heights|5|6|
|2-Wheel|Colonial Heights|6|4|
|2-Wheel|Colonial Heights|7|4|
|2-Wheel|Colonial Heights|8|3|
|2-Wheel|Colonial Heights|9|5|
|2-Wheel|Colonial Heights|10|2|
|2-Wheel|Colonial Heights|11|1|
|2-Wheel|Fairfax GMU|3|6|
|2-Wheel|Fairfax GMU|4|4|
|2-Wheel|Fairfax GMU|5|4|
|2-Wheel|Fairfax GMU|6|2|
|2-Wheel|Fairfax GMU|7|5|
|2-Wheel|Fairfax GMU|8|3|
|2-Wheel|Fairfax GMU|9|4|
|2-Wheel|Fairfax GMU|10|3|
|2-Wheel|Manassas GMU|3|4|
|2-Wheel|Manassas GMU|4|6|
|2-Wheel|Manassas GMU|5|8|
|2-Wheel|Manassas GMU|6|6|
|2-Wheel|Manassas GMU|7|3|
|2-Wheel|Manassas GMU|8|5|
|2-Wheel|Manassas GMU|9|3|
|2-Wheel|Manassas GMU|10|2|
|2-Wheel|Manassas GMU|11|2|
|2-Wheel|Manassas Mall|1|1|
|2-Wheel|Manassas Mall|2|5|
|2-Wheel|Manassas Mall|3|7|
|2-Wheel|Manassas Mall|4|7|
|2-Wheel|Manassas Mall|5|6|
|2-Wheel|Manassas Mall|6|8|
|2-Wheel|Manassas Mall|7|7|
|2-Wheel|Manassas Mall|8|6|
|2-Wheel|Manassas Mall|9|3|
|2-Wheel|Manassas Mall|10|6|
|2-Wheel|Manassas Mall|11|1|
|2-Wheel|Newport News|1|1|
|2-Wheel|Newport News|2|6|
|2-Wheel|Newport News|3|8|
|2-Wheel|Newport News|4|6|
|2-Wheel|Newport News|5|12|
|2-Wheel|Newport News|6|8|
|2-Wheel|Newport News|7|6|
|2-Wheel|Newport News|8|10|
|2-Wheel|Newport News|9|7|
|2-Wheel|Newport News|10|9|
|2-Wheel|Newport News|11|2|
|2-Wheel|Stafford|1|1|
|2-Wheel|Stafford|2|1|
|2-Wheel|Stafford|3|3|
|2-Wheel|Stafford|4|3|
|2-Wheel|Stafford|5|2|
|2-Wheel|Stafford|6|3|
|2-Wheel|Stafford|7|3|
|2-Wheel|Stafford|8|3|
|2-Wheel|Stafford|9|3|
|2-Wheel|Virginia Beach|1|1|
|2-Wheel|Virginia Beach|2|5|
|2-Wheel|Virginia Beach|3|7|
|2-Wheel|Virginia Beach|4|5|
|2-Wheel|Virginia Beach|5|7|
|2-Wheel|Virginia Beach|6|5|
|2-Wheel|Virginia Beach|7|5|
|2-Wheel|Virginia Beach|8|4|
|2-Wheel|Virginia Beach|9|3|
|2-Wheel|Virginia Beach|10|3|
|2-Wheel|Virginia Beach|11|2|
|2-Wheel|Woodbridge|3|6|
|2-Wheel|Woodbridge|4|7|
|2-Wheel|Woodbridge|5|9|
|2-Wheel|Woodbridge|6|6|
|2-Wheel|Woodbridge|7|5|
|2-Wheel|Woodbridge|8|7|
|2-Wheel|Woodbridge|9|4|
|2-Wheel|Woodbridge|10|5|
|2-Wheel|Woodbridge|11|1|
|3-Wheel|Clarksburg|3|1|
|3-Wheel|Clarksburg|5|2|
|3-Wheel|Clarksburg|6|2|
|3-Wheel|Clarksburg|7|1|
|3-Wheel|Clarksburg|8|1|
|3-Wheel|Clarksburg|9|1|
|3-Wheel|Clarksburg|10|1|
|3-Wheel|Colonial Heights|3|1|
|3-Wheel|Colonial Heights|4|1|
|3-Wheel|Colonial Heights|6|2|
|3-Wheel|Colonial Heights|7|1|
|3-Wheel|Colonial Heights|8|1|
|3-Wheel|Colonial Heights|9|1|
|3-Wheel|Colonial Heights|10|1|
|3-Wheel|Manassas Mall|3|1|
|3-Wheel|Manassas Mall|5|1|
|3-Wheel|Manassas Mall|6|1|
|3-Wheel|Manassas Mall|7|1|
|3-Wheel|Manassas Mall|8|1|
|3-Wheel|Manassas Mall|9|1|
|3-Wheel|Manassas Mall|10|1|
|3-Wheel|Manassas Mall|11|1|
|3-Wheel|Newport News|4|1|
|3-Wheel|Newport News|5|1|
|3-Wheel|Newport News|7|1|
|3-Wheel|Newport News|9|1|
|3-Wheel|Newport News|10|1|
|3-Wheel|Newport News|11|1|
|3-Wheel|Stafford|3|1|
|3-Wheel|Stafford|4|1|
|3-Wheel|Stafford|5|1|
|3-Wheel|Stafford|6|1|
|3-Wheel|Stafford|7|1|
|3-Wheel|Stafford|8|1|
|3-Wheel|Stafford|9|1|
|3-Wheel|Virginia Beach|2|1|
|3-Wheel|Virginia Beach|3|1|
|3-Wheel|Virginia Beach|5|1|
|3-Wheel|Virginia Beach|6|1|
|3-Wheel|Virginia Beach|7|1|
|3-Wheel|Virginia Beach|8|2|
|3-Wheel|Virginia Beach|9|1|
|3-Wheel|Virginia Beach|10|1|
|3-Wheel|Woodbridge|3|1|
|3-Wheel|Woodbridge|4|1|
|3-Wheel|Woodbridge|5|1|
|3-Wheel|Woodbridge|6|1|
|3-Wheel|Woodbridge|7|1|
|3-Wheel|Woodbridge|8|1|
|3-Wheel|Woodbridge|10|1|
|ARC|Manassas Mall|4|1|
|BRC2|Colonial Heights|4|1|
|BRC2|Manassas Mall|4|1|
|BRC2|Manassas Mall|5|2|
|BRC2|Manassas Mall|6|1|
|BRC2|Manassas Mall|7|1|
|BRC2|Manassas Mall|8|1|
|BRC2|Manassas Mall|10|1|
|BRC2|Manassas Mall|11|1|
|BRC2|Woodbridge|3|2|
|BRC2|Woodbridge|6|1|
|BRC2|Woodbridge|8|1|
|BRC2|Woodbridge|9|1|
|BRC2|Woodbridge|10|1|
|IME|Colonial Heights|9|2|
|IME|Manassas Mall|4|1|
|IME|Manassas Mall|5|1|
|IME|Manassas Mall|8|1|
|IME|Manassas Mall|9|2|
|IME|Manassas Mall|10|2|
|IME|Newport News|4|2|
|IME|Newport News|5|3|
|IME|Newport News|9|2|
|IME|Virginia Beach|4|1|
|IME|Virginia Beach|5|1|
|IME|Virginia Beach|6|1|
|IME|Woodbridge|4|2|
|IME|Woodbridge|5|2|
|IME|Woodbridge|7|2|
|IME|Woodbridge|8|1|
|IME|Woodbridge|9|1|
|IME|Woodbridge|10|1|

## STEP 4 r2 - against the builder's files (read only after STEP 3 above)

Read: `PRU 2027 for Rick - 2026-11-29\PRU detail by type site month.csv`, its `notes.md`, the format `C:\AI_Building\AI_Financials\04 Budget\2027\04 PowerRide University\PRU FOR RICK - the format.md`, `TIE.txt`. My compare program is `r2b.py`, in the same scratchpad folder as r2a.py.

- **Rows:** 169 data rows, every one equal to my count, and 0 mismatches either way. Every cell I count appears; no zero rows; no duplicates. Total 497.
- **Format:** the header is exactly `year,measure,class_type,site,month,value`. Every row has year 2026 and measure `classes`. Every class_type and site is spelled as the format lists them, months run `Jan` to `Dec`, and every value is a plain whole number. The file is UTF-8 with no BOM and CRLF line ends; the format does not set line ends.
- **Adds up to the 45-row CSV:** summed by site x type, with IME mapped to `Start/First Ride/IME`, all 45 rows are equal. By type: 2-Wheel 399, 3-Wheel 54, ARC 1, BRC2 15, IME 28.
- **45-row CSV md5:** 60b89f03f3e673a1332f0292d95564f0, unchanged.
- **TIE.txt:** it now names the RESCH class, `unknown code/site [('R261227-ACPS1', 'RESCH', 'CPSWB', '2026-12-27')]`. "after 11/20/26" is now 21, which is correct: 22 minus that class.
- **notes.md, its numbers:**
  - Tie table 399/398, 54/54, 1/1, 15/15, 28/28, 497/496: right.
  - BRCE 346/345: right.
  - G94:H104: right.
  - The md5 73f114c2... is right. The H: drive file has the same md5 as the bench copy I counted.
  - The RESCH class line and "Zero rows left out": right.
  - **Wrong:** "The format names 01/01/26-12/31/26". The format's own line names the 2026 summary as "Class_Data's summary, 01/01/26-12/20/26". It names 12/20, not 12/31, so the note says the format and the summary disagree when they do not.

RESULT: FAIL - one wrong statement in notes.md (the date the format names). Every count in the detail CSV, the 45-row CSV and TIE.txt is right.

## r3 - recheck after the one sentence was deleted from notes.md

- **notes.md now:** 1,921 bytes, md5 d0690cff3032925ef7713fca2d110357, last written 15:36:05.
  - The wrong sentence about the format's dates is gone.
  - Every other statement and number is as I checked it in r2, and each one is right against the format as it stands: 399/398, 54/54, 1/1, 15/15, 28/28, 497/496, BRCE 346/345, G94:H104, the source md5 73f114c2..., the RESCH class, the nine sites and five types, and zero rows left out.
  - The file shrank by 77 bytes. That is the sentence plus the blank line that stood before the tie table. The "| class_type |" table now starts on the line right after "G94:H104.", so some Markdown viewers may show it as plain text. This is cosmetic; no number changes.
- **Detail CSV:** 6,846 bytes, md5 27da6d6faffe0ebfb61777842afc7fec.
  - I did not record its md5 in r2, so I cannot compare md5s.
  - The size is the same as at r2 and its last write is still 15:34:00, before my r2 check.
  - A re-run of r2b.py gives 169 rows, 0 mismatches, total 497, and a tie to all 45 rows of the 45-row CSV.
- **45-row CSV:** md5 60b89f03f3e673a1332f0292d95564f0, unchanged.

RESULT: PASS
