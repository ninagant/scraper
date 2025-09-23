# CoinGecko Crypto Scraper

This project scrapes cryptocurrency data from [CoinGecko](https://www.coingecko.com/) and stores it in a PostgreSQL database. It uses Selenium for web scraping and psycopg2 for database interaction.

## Project Structure

- `coin_gecko_scraper.py`: Scrapes crypto data from CoinGecko and outputs it as a list of dictionaries.
- `psql_connection.py`: Loads environment variables, scrapes data, and inserts it into the PostgreSQL database.
- `db.sql`: SQL schema for the database tables.
- `coin_gecko_data.csv`: Example output data in CSV format.
- `requirements.txt`: Python dependencies.
- `scraper.sh`: Bash script to run the scraper and database loader.
- `.env`: Environment variables for database connection.

## Database Tables

Defined in [`db.sql`](db.sql):

- **coin_data**: Main table for current coin data.
- **stg_coin_data**: Staging table for temporary data before moving to main/history tables.
- **coin_data_history**: Historical record of all coin data loads.

All tables have the following columns:
- `id` (UUID, primary key)
- `name` (VARCHAR)
- `symbol` (VARCHAR)
- `price` (VARCHAR)
- `change_1h`, `change_24h`, `change_7d` (VARCHAR)
- `volume_24h` (VARCHAR)
- `market_cap` (VARCHAR)
- `created_date` (TIMESTAMP)
- `created_by` (VARCHAR)

## Setup Instructions

1. **Clone the repository** and navigate to the project folder.

2. **Install Python dependencies**:
    ```sh
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

3. **Set up PostgreSQL**:
    - Create a database named as specified in `.env` (`Coin_Gecko_Scrape`).
    - Run the SQL schema:
      ```sh
      psql -U postgres -d Coin_Gecko_Scrape -f db.sql
      ```

4. **Configure environment variables**:
    - Edit `.env` with your PostgreSQL credentials.

5. **Run the scraper and loader**:
    - Using the shell script:
      ```sh
      bash scraper.sh
      ```
    - Or manually:
      ```sh
      python psql_connection.py
      ```

## How It Works

- [`coin_gecko_scraper.py`](coin_gecko_scraper.py) scrapes data from CoinGecko using Selenium.
- [`psql_connection.py`](psql_connection.py) loads the scraped data and inserts it into the database.
- Data is first loaded into `stg_coin_data`, then moved to `coin_data` and `coin_data_history`.

## Example Data

See [`coin_gecko_data.csv`](coin_gecko_data.csv) for sample output.

## Requirements

See [`requirements.txt`](requirements.txt) for all dependencies.

## Note

The coin_gecko_scraper.cpython-313.pyc should be in the __pycache__ folder
