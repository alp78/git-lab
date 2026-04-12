-- Validate trading calendar has no gaps for active exchanges
SELECT
    exchange_code,
    date,
    LAG(date) OVER (
        PARTITION BY exchange_code
        ORDER BY date
    ) AS prev_date,
    DATE_DIFF(
        date,
        LAG(date) OVER (
            PARTITION BY exchange_code
            ORDER BY date
        ),
        DAY
    ) AS gap_days
FROM `bq-wh-nb.stoxx_bronze.trading_calendar`
WHERE date >= '2025-01-01'
  AND is_trading_day = TRUE
ORDER BY exchange_code, date
LIMIT 100
