WITH source AS (
    SELECT * FROM {{ source('raw', 'daily_prices') }}
),

renamed AS (
    SELECT
        ticker,
        trade_date,
        open_price   AS open,
        high_price   AS high,
        low_price    AS low,
        close_price  AS close,
        volume
    FROM source
    WHERE trade_date >= '2020-01-01'
)

SELECT * FROM renamed
