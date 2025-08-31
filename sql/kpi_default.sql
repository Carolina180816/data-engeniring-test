WITH bounds AS (
  SELECT
    MAX(date) AS max_date,
    MAX(date) - INTERVAL 29 DAYS AS cur_start,
    MAX(date) - INTERVAL 59 DAYS AS prev_start,
    MAX(date) - INTERVAL 30 DAYS AS prev_end
  FROM fact_ads
),

current_period AS (
  SELECT SUM(spend) AS spend, SUM(conversions) AS conversions
  FROM fact_ads, bounds
  WHERE date BETWEEN bounds.cur_start AND bounds.max_date
),
previous_period AS (
  SELECT SUM(spend) AS spend, SUM(conversions) AS conversions
  FROM fact_ads, bounds
  WHERE date BETWEEN bounds.prev_start AND bounds.prev_end
),
metrics AS (
  SELECT
    cp.spend AS spend_cur,
    pp.spend AS spend_prev,
    cp.conversions AS conv_cur,
    pp.conversions AS conv_prev,
    CASE WHEN cp.conversions > 0 THEN cp.spend / cp.conversions ELSE NULL END AS cac_cur,
    CASE WHEN pp.conversions > 0 THEN pp.spend / pp.conversions ELSE NULL END AS cac_prev,
    CASE WHEN cp.spend > 0 THEN cp.conversions * 100.0 / cp.spend ELSE NULL END AS roas_cur,
    CASE WHEN pp.spend > 0 THEN pp.conversions * 100.0 / pp.spend ELSE NULL END AS roas_prev
  FROM current_period cp, previous_period pp
)
SELECT
  *,
  CASE WHEN spend_prev > 0 THEN (spend_cur - spend_prev) / spend_prev ELSE NULL END AS spend_delta_pct,
  CASE WHEN conv_prev > 0 THEN (conv_cur - conv_prev) / conv_prev ELSE NULL END AS conv_delta_pct,
  CASE WHEN cac_prev > 0 THEN (cac_cur - cac_prev) / cac_prev ELSE NULL END AS cac_delta_pct,
  CASE WHEN roas_prev > 0 THEN (roas_cur - roas_prev) / roas_prev ELSE NULL END AS roas_delta_pct
FROM metrics;
