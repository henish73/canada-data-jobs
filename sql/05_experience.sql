-- Experience asked. Only some postings state it, so the count is shown with the share.
SELECT
    experience,
    count(*)                                            AS postings,
    round(100.0 * count(*) / sum(count(*)) OVER (), 1)  AS share_pct
FROM postings
WHERE experience IS NOT NULL AND experience <> 'NA'
GROUP BY experience
ORDER BY CASE experience
    WHEN 'No experience' THEN 0 WHEN '1 to less than 7 months' THEN 1
    WHEN '7 months to less than 1 year' THEN 2 WHEN '1 year to less than 2 years' THEN 3
    WHEN '2 years to less than 3 years' THEN 4 WHEN '3 years to less than 5 years' THEN 5 ELSE 6 END;
