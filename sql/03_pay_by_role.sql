-- Middle yearly pay by role, three ways: every listing, without repeated ranges, direct employers only.
-- A repeated range is the same code, amounts and pay period on 20 or more postings.
WITH flagged AS (
    SELECT *, count(*) OVER (PARTITION BY noc, pay_min, pay_max, pay_period) >= 20 AS is_repeated
    FROM postings
)
SELECT
    role,
    count(*)                                  AS postings,
    count(employer_pay)                       AS with_pay,
    round(quantile_cont(employer_pay, 0.25))  AS low_quarter,
    round(median(employer_pay))               AS median_pay,
    round(quantile_cont(employer_pay, 0.75))  AS high_quarter,
    round(median(listed_pay))                 AS median_pay_all_listings,
    round(median(listed_pay) FILTER (WHERE NOT is_repeated)) AS median_pay_without_repeats
FROM flagged
GROUP BY role
ORDER BY median_pay DESC NULLS LAST;
