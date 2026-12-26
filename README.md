# Data jobs in Canada, from Job Bank open data

Live page: https://henishp.com/data/jobs/

**Question:** what does a data job posted on Canada's Job Bank look like (where, pay, experience asked), and how has its share changed since January 2025?

**What I found:** the pay column cannot be used as downloaded. Partner job boards copy in most of the ads, and many carry the same wide wage range. For data engineers, the middle pay is about 110k with every listing and 95k with direct employer postings only. That gap held up when whole pay ranges were resampled (95% range 4k to 30k). Data scientists show a gap too, 104k against 96k, but it could be luck (3k below zero to 13k above), so it is not claimed as a finding.

## Run it

```bash
pip install -r requirements.txt
python src/fetch.py     # about 1 GB into data/raw
python src/build.py     # writes web/data.json and web/data_jobs.csv
python -m pytest tests
python -m http.server 8000 -d web
```

## What is a data job here

NOC 21211 (data scientists) or 21223 (database analysts and data administrators), or a title containing data analyst, data engineer, data scientist, data analytics, business intelligence, reporting analyst, Power BI, BI developer, BI analyst or database analyst. NOC 21222 is left out because it is mostly general IT analyst postings.

## SQL

| File | Question |
|---|---|
| sql/01_postings.sql | Which postings are data jobs, what role, what pay |
| sql/02_by_month.sql | Share of all postings, with a three month window |
| sql/03_pay_by_role.sql | Middle pay by role, direct against every listing |
| sql/04_by_province.sql | Where the postings are |
| sql/05_experience.sql | Experience asked |
| sql/06_repeated_ranges.sql | The wage ranges that repeat |

## Limits

Job Bank is one board and not the whole market. Partner board postings carry no experience field. The data has no skills column. Treating a repeated range as a default is my reading of the pattern; the file does not say how partner boards fill it.

## Licence of the data

Contains information licensed under the Open Government Licence, Canada.

## A warning about November 2026

That month holds 9,261 partner board rows titled 'information technology (IT) analyst' whose original titles read like 'Remote Video Specialist (...)', almost all first posted on 27 November, spread over 750 cities. They look like bulk posts. They are not counted as data jobs, but they are in the total used for the share per 1,000 postings. Without them the 1.56 figure for the three months to November 2026 would be about 1.68.

## Power BI

[powerbi/README.md](powerbi/README.md) has a small star schema, DAX measures and check values for building a report on this data.
