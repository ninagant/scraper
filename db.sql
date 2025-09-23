CREATE TABLE IF NOT EXISTS coin_data (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    symbol VARCHAR(50),
    price VARCHAR(150),
    change_1h VARCHAR(150),
    change_24h VARCHAR(150),
    change_7d VARCHAR(150),
    volume_24h VARCHAR(150),
    market_cap VARCHAR(150),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(50) DEFAULT 'scraper',
);

CREATE TABLE IF NOT EXISTS stg_coin_data (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    symbol VARCHAR(50),
    price VARCHAR(150),
    change_1h VARCHAR(150),
    change_24h VARCHAR(150),
    change_7d VARCHAR(150),
    volume_24h VARCHAR(150),
    market_cap VARCHAR(150),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(50) DEFAULT 'scraper',
);

CREATE TABLE IF NOT EXISTS coin_data_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    symbol VARCHAR(50),
    price VARCHAR(150),
    change_1h VARCHAR(150),
    change_24h VARCHAR(150),
    change_7d VARCHAR(150),
    volume_24h VARCHAR(150),
    market_cap VARCHAR(150),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(50) DEFAULT 'scraper',
);