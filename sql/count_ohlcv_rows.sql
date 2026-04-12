-- Count rows per OHLCV table for data completeness check
SELECT
    'eurostoxx50_ohlcv' AS table_name,
    COUNT(*) AS row_count,
    MIN(date) AS earliest,
    MAX(date) AS latest
FROM `bq-wh-nb.stoxx_bronze.eurostoxx50_ohlcv`
UNION ALL
SELECT
    'stoxxasia50_ohlcv',
    COUNT(*),
    MIN(date),
    MAX(date)
FROM `bq-wh-nb.stoxx_bronze.stoxxasia50_ohlcv`
UNION ALL
SELECT
    'stoxxusa50_ohlcv',
    COUNT(*),
    MIN(date),
    MAX(date)
FROM `bq-wh-nb.stoxx_bronze.stoxxusa50_ohlcv`
