WITH source AS (
    SELECT * FROM {{ source('stoxx_bronze', 'trading_calendar') }}
),

cleaned AS (
    SELECT
        exchange_code,
        trade_date,
        is_trading_day,
        ROW_NUMBER() OVER (
            PARTITION BY exchange_code, trade_date
            ORDER BY _loaded_at DESC
        ) AS rn
    FROM source
)

SELECT * FROM cleaned WHERE rn = 1
