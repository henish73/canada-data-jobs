# Build the Power BI report yourself

This folder gives you clean tables and the numbers your report should show. The report itself is not here. Build it yourself, so you can explain every part of it. It takes about two or three hours the first time.

## Before you start

Install Power BI Desktop from the Microsoft Store. It is free. Run `python powerbi/make_model.py` if the `data` folder is empty.

## 1. Load

Use Get data, Text/CSV, and load the four files in `powerbi/data`. In Power Query, check that `month_start` is a Date and that the pay columns are Decimal numbers.

## 2. Model

In Model view, make three relationships, each one to many, single direction.

| From (one) | To (many) |
|---|---|
| dim_month[month_start] | fact_postings[month_start] |
| dim_role[role] | fact_postings[role] |
| dim_province[province] | fact_postings[province] |

Why a star schema: the facts are one row per posting, and the small tables are what you filter by. Be ready to say that in an interview.

## 3. Measures

```dax
Postings = COUNTROWS ( fact_postings )

Employer median pay = MEDIAN ( fact_postings[employer_pay] )

Listed median pay = MEDIAN ( fact_postings[listed_pay] )

Listed median without repeats =
CALCULATE ( [Listed median pay], fact_postings[is_repeated_range] = FALSE () )

Partner share =
DIVIDE ( CALCULATE ( [Postings], fact_postings[from_partner_board] = TRUE () ), [Postings] )

Postings per 1000 = DIVIDE ( 1000 * [Postings], SUM ( dim_month[all_postings] ) )
```

`Postings per 1000` only makes sense by month or year. A role or province filter changes the top of the fraction and not the bottom, which gives that role's share of all postings.

## 4. Pages

Page one, the question: cards for Postings, Employer median pay and Partner share, a line of Postings per 1000 by month, a bar of Postings by province.

Page two, the finding: a clustered bar by role with the three pay measures, and a slicer for year. Put one sentence on the page that says what the reader should notice.

## 5. Check your numbers

With no filters you should see these. If you do not, find out why before going on.

| Measure | Value |
|---|---|
| Postings | 3,382 |
| Employer median pay | 91,520 |
| Listed median pay | 95,680 |
| Partner share | 81.1% |
| Postings per 1000 (all months together) | 2.45 |
| Data scientist, listed median | 103,730 |
| Data scientist, listed without repeats | 96,000 |
| Data scientist, employer median | 96,000 |

## 6. After it works

Save screenshots of both pages to `powerbi/screenshots`, save the `.pbix` here, and add one LEARNING_LOG entry in your own words. Only then add Power BI to your resume.
