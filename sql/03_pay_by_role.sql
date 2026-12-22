-- Middle yearly pay by role, from direct employer postings, beside what you get if you use every listing.
SELECT
    role,
    count(*)                                  AS postings,
    count(employer_pay)                       AS with_pay,
    round(quantile_cont(employer_pay, 0.25))  AS low_quarter,
    round(median(employer_pay))               AS median_pay,
    round(quantile_cont(employer_pay, 0.75))  AS high_quarter,
    round(median(listed_pay))                 AS median_pay_all_listings
FROM postings
GROUP BY role
ORDER BY median_pay DESC NULLS LAST;
