-- Where the postings are, with each province's share.
SELECT
    province,
    count(*)                                            AS postings,
    round(100.0 * count(*) / sum(count(*)) OVER (), 1)  AS share_pct,
    round(median(employer_pay))                           AS median_pay
FROM postings
WHERE province IS NOT NULL AND province <> 'NA'
GROUP BY province
ORDER BY postings DESC
LIMIT 8;
