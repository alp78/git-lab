-- Migration: 001_add_market_hours
-- Adds market hours table for exchange scheduling

CREATE TABLE IF NOT EXISTS market_hours (
    exchange_code VARCHAR(10) PRIMARY KEY,
    open_time     TIME NOT NULL,
    close_time    TIME NOT NULL,
    timezone      VARCHAR(50) NOT NULL,
    is_active     BOOLEAN DEFAULT TRUE
);

INSERT INTO market_hours (exchange_code, open_time, close_time, timezone) VALUES
    ('NYSE', '09:30', '16:00', 'America/New_York'),
    ('LSE',  '08:00', '16:30', 'Europe/London'),
    ('TSE',  '09:00', '15:00', 'Asia/Tokyo');
