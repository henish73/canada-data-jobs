# Learning log

## 2026-12-21: first build
- What: download, clean in SQL (DuckDB), five questions, one static page.
- Found: partner boards repeat one wage range across an occupation code. Pay uses direct postings only.
- Corrected the same night: I first blamed a data engineer pay gap on the repeated ranges. Removing them barely changed that number. Test the cause before writing it.
- Why share and not count: all postings were about twice as high in early 2025, so raw counts mislead.
- What would break it: Job Bank renaming columns, or changing the file encoding (it is UTF-16 with tabs).
- Alternative: Power BI. Not used here. A static page needs no account to view.
- Practise saying out loud: what a CTE is, what the WINDOW clause in 02 does, why median and not average.
