# Job 16, blind check r9: FAIL, 2 wording findings (the checker's words, filed by Angie)

- **Page checked:** job16 6327604c.html.
- **The checker's own file:** C:\AI_Building\AI_MISC\06 Benches\2026-12-15 PRU business tracker job 16 - ANGIE-HOME-8da50e18\CHECKER r9\FINDINGS.md.
- **Where this stands:** this is the ninth failed check. Every figure and chart point matched the checker's count, both round-8 repairs are present, and the checker says the shape of the page is not the problem.

1. **On a 2027-dated file, the header gives the last booking week, not the file's date.** For example, a copy dated 2027-03-14 says "2027 to 2027-06-13". The cause is that the header uses lastWe 2027, and that date includes bookings.
2. **On a 2026-dated file that holds 2027 bookings, the 2027 Actual cards still say "no 2027 data yet".** The header on the same page says the bookings are held back (the kpi3 branch for LAST27<0).

**The checker's alternatives:**
- For finding 1: the header says "2027 to <the file's date>", or it drops the 2027 date.
- For finding 2: the cards say "held back until January's first file", or one neutral line, "2027 Actual: starts with January's first file".

**Noted, not filed:** the Coaches tab reads only the 2024 to 2026 student sheets, so 2027 coach figures would never appear. That belongs to the next build.
