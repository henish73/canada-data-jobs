-- Data postings per 1,000 postings, with a three month rolling figure.
SELECT
    t.month,
    count(p.posting_id)                                        AS data_postings,
    t.all_postings,
    round(1000.0 * count(p.posting_id) / t.all_postings, 2)    AS per_1000,
    round(1000.0 * sum(count(p.posting_id)) OVER w / sum(t.all_postings) OVER w, 2) AS per_1000_3m
FROM month_totals t
LEFT JOIN postings p USING (month)
GROUP BY t.month, t.all_postings
WINDOW w AS (ORDER BY t.month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
ORDER BY t.month;
