# Metrics evidence

Measured 2026-12-21 with `python src/fetch.py`, `python src/build.py`, `python -m pytest tests`. Source: Job Bank monthly files, 2025-01 to 2026-11. Numbers are also in web/data.json.

| Claim | Value | Where it comes from |
|---|---|---|
| Months read | 23 | summary |
| All postings read | 1,379,092 | summary |
| Data postings | 3,382 | sql/01_postings.sql |
| From partner boards | 2,743 | External Indicator = 1 |
| Direct postings with usable pay | 638 | employer_pay |
| Middle employer pay | 91,520 | summary |
| Data scientist middle pay: every listing, repeats removed, direct only | 103,730 / 96,000 / 96,000 | sql/03_pay_by_role.sql |
| Largest repeated range | 241 postings, $30.00 to $69.74 an hour, all from partner boards | sql/06_repeated_ranges.sql |
| Data share, 3 months to 2025-03 and to 2026-11 | 3.55 and 1.56 per 1,000 | sql/02_by_month.sql |
| Postings that state experience | 639 | sql/05_experience.sql |
| Tests | 4 passed | tests/test_build.py |
