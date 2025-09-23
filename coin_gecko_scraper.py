from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

options = Options()
# options.add_argument("--start-maximized")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--headless")

class scraper_manager:
    def __init__(self):
        self.driver = None

    def start_driver(self):
        if not self.driver:
            self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        return self.driver


    def scrape_coin_gecko(self):
        driver = self.start_driver()
        base_url = "https://www.coingecko.com/"
        coin_data = []

        for i in range(1, 4):
            print(f"Scraping page {i}...")
            driver.get(f"{base_url}?page={i}")

            # Wait until at least one coin name cell is loaded
            WebDriverWait(driver, 15).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table tbody tr td:nth-child(3)"))
            )

            rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
            for row in rows:
                cols = row.find_elements(By.TAG_NAME, "td")
                if len(cols) >= 10:
                    link_element = cols[2].find_element(By.TAG_NAME, "a")
                    name_element = link_element.find_element(By.CSS_SELECTOR, "div.tw-font-semibold")
                    symbol_element = cols[2].find_element(By.CSS_SELECTOR, "div.tw-text-xs")

                    symbol = symbol_element.text.strip().upper()
                    full_text = name_element.text.strip()
                    name = full_text.replace(symbol, "").strip()

                    if not name:
                        try:
                            img_tag = link_element.find_element(By.TAG_NAME, "img")
                            name = img_tag.get_attribute("alt").strip()
                        except Exception as e:
                            name = symbol

                    price = cols[4].text.strip()
                    change_1h = cols[5].text.strip()
                    change_24h = cols[6].text.strip()
                    change_7d = cols[7].text.strip()
                    volume_24h = cols[9].text.strip()
                    market_cap = cols[10].text.strip()
                    coin_data.append({
                        "Name": name.lower(),
                        "Symbol": symbol,
                        "Price": price,
                        "Change_1h": change_1h,
                        "Change_24h": change_24h,
                        "Change_7d": change_7d,
                        "Volume_24h": volume_24h,   
                        "Market_Cap": market_cap
                    })

        time.sleep(2)

        driver.quit()

        return coin_data

if __name__ == "__main__":
    manager = scraper_manager()
    data = manager.scrape_coin_gecko()
    print(data)
    df = pd.DataFrame(data)
    print(df.head())