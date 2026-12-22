-- The wage ranges that repeat the most, and how often they come from partner boards.
SELECT
    noc,
    pay_min,
    pay_max,
    count(*)                                                        AS postings,
    count(DISTINCT city)                                            AS cities,
    round(100.0 * count(*) FILTER (WHERE from_partner_board) / count(*)) AS partner_pct
FROM postings
WHERE pay_period = 'Hour'
GROUP BY noc, pay_min, pay_max
ORDER BY postings DESC
LIMIT 4;
