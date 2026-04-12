-- Assert no trading calendar entries exist in the future
SELECT
    exchange_code,
    date
FROM {{ ref('stg_trading_calendar') }}
WHERE date > CURRENT_DATE()
