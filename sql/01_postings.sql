-- One row per data job posting, with a role group and a yearly pay figure.
-- raw_postings holds the monthly files as text. month_totals holds all postings per month.
CREATE OR REPLACE TABLE postings AS
WITH typed AS (
    SELECT
        "WIC Job Location Snapshot ID"      AS posting_id,
        month,
        lower("Job Title")                  AS title,
        left("NOC21 Code", 5)               AS noc,
        "Province/Territory"                AS province,
        "City"                              AS city,
        "External Indicator" = '1'          AS from_partner_board,
        "Experience Level"                  AS experience,
        "Salary Per"                        AS pay_period,
        TRY_CAST("Salary Minimum" AS DOUBLE) AS pay_min,
        TRY_CAST("Salary Maximum" AS DOUBLE) AS pay_max,
        TRY_CAST("Vacancy Count" AS INTEGER) AS vacancies
    FROM raw_postings
),
chosen AS (
    -- A data job: NOC 21211 or 21223, or a data job title.
    SELECT * FROM typed
    WHERE noc IN ('21211', '21223')
       OR regexp_matches(title, 'data analyst|data engineer|business intelligence|reporting analyst|data scientist|data analytics|power bi|bi developer|bi analyst|database analyst')
),
grouped AS (
    SELECT *,
        CASE
            WHEN regexp_matches(title, 'data engineer') THEN 'Data engineer'
            WHEN regexp_matches(title, 'data scien') THEN 'Data scientist'
            WHEN regexp_matches(title, 'business intelligence|power bi|\bbi ') THEN 'Business intelligence'
            WHEN regexp_matches(title, 'database|\bdba\b|data admin|administrator, data|data architect|data modell?er') THEN 'Database and architecture'
            WHEN regexp_matches(title, 'artificial intelligence|machine learning') THEN 'AI and machine learning'
            WHEN regexp_matches(title, 'analyst|analytics') THEN 'Data analyst'
            ELSE 'Other data role'
        END AS role,
        -- Full time hours: 2,080 a year.
        (pay_min + coalesce(pay_max, pay_min)) / 2 *
        CASE pay_period
            WHEN 'Hour' THEN 2080 WHEN 'Day' THEN 260 WHEN 'Week' THEN 52
            WHEN 'Bi-weekly' THEN 26 WHEN 'Month' THEN 12 WHEN 'Year' THEN 1
        END AS yearly_pay_raw
    FROM chosen
)
SELECT *,
    -- Outside 25,000 to 300,000 is treated as a typing error and left out of pay figures.
    CASE WHEN yearly_pay_raw BETWEEN 25000 AND 300000 THEN yearly_pay_raw END AS listed_pay,
    -- Partner boards repeat one wide range across a whole occupation code (see 06_repeated_ranges.sql),
    -- so only postings made directly on Job Bank count as an employer's pay.
    CASE WHEN NOT from_partner_board AND yearly_pay_raw BETWEEN 25000 AND 300000 THEN yearly_pay_raw END AS employer_pay
FROM grouped;
