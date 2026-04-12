-- Assert no trading calendar entries exist in the future
SELECT
    exchange_code,
    trade_date
FROM {{ ref('stg_trading_calendar') }}
WHERE trade_date > CURRENT_DATE()
