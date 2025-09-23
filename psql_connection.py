import psycopg2
import coin_gecko_scraper
from dotenv import load_dotenv
import os

class db_manager:
    def __init__(self):
        load_dotenv()
    def create_table_with_data(self):
        try:
            manager = coin_gecko_scraper.scraper_manager()
            data = manager.scrape_coin_gecko()
            conn = psycopg2.connect(
                host=os.getenv("DB_HOSTNAME"),
                dbname=os.getenv("DB_NAME"),
                user=os.getenv("DB_USERNAME"),
                password=os.getenv("DB_PASSWORD"),
                port=int(os.getenv("DB_PORT"))
            )
            print("Connection to PostgreSQL DB successful")
            cur = conn.cursor()
            cur.execute("""
                TRUNCATE TABLE stg_coin_data;
            """)

            insert_script = """
                INSERT INTO stg_coin_data (name, symbol, price, change_1h, change_24h, change_7d, volume_24h, market_cap)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
            """

            for i, coin in enumerate(data):
                try:
                    # Extract values from the dictionary
                    cur.execute(insert_script, (
                        str(coin.get("Name", "")),
                        str(coin.get("Symbol", "")),
                        str(coin.get("Price", "")),
                        str(coin.get("Change_1h", "")),
                        str(coin.get("Change_24h", "")),
                        str(coin.get("Change_7d", "")),
                        str(coin.get("Volume_24h", "")),
                        str(coin.get("Market_Cap", ""))
                    ))
                        
                except Exception as item_error:
                    print(f"Error inserting record {i}: {item_error}")
                    print(f"Record: {coin}")
                    continue

            cur.execute("""
                TRUNCATE TABLE coin_data;""")
                
            cur.execute("""
                INSERT INTO coin_data select * from stg_coin_data;
            """)
            cur.execute("""
                INSERT INTO coin_data_history select * from stg_coin_data;
            """)

            conn.commit()
            print("Table created successfully")
        except Exception as e:
            print(f"The error '{e}' occurred")
        finally:
            if cur is not None:
                cur.close()
            if conn is not None:
                conn.close()

if __name__ == "__main__":
    manager = db_manager()
    manager.create_table_with_data()
    print("Data inserted successfully")