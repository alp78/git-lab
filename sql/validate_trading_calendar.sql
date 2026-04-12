-- Validate trading calendar has no gaps for active exchanges
SELECT
    exchange_code,
    trade_date,
    LAG(trade_date) OVER (
        PARTITION BY exchange_code
        ORDER BY trade_date
    ) AS prev_date,
    DATE_DIFF(
        trade_date,
        LAG(trade_date) OVER (
            PARTITION BY exchange_code
            ORDER BY trade_date
        ),
        DAY
    ) AS gap_days
FROM `bq-wh-nb.stoxx_bronze.trading_calendar`
WHERE trade_date >= '2025-01-01'
ORDER BY exchange_code, trade_date
LIMIT 100
