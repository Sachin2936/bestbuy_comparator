from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

def scrape_myntra(query):
    url = f"https://www.myntra.com/{query.replace(' ', '-')}"
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get(url)
    time.sleep(2)
    soup = BeautifulSoup(driver.page_source, "lxml")
    driver.quit()
    results = []
    for card in soup.select("li.product-base")[:5]:
        title = card.select_one("h3.product-brand")
        pname = card.select_one("h4.product-product")
        price = card.select_one("div.product-price")
        link = card.select_one("a")
        if pname and price:
            results.append({
                "Website": "Myntra",
                "Product": f"{title.get_text().strip()} {pname.get_text().strip()}",
                "Price": float(price.get_text().strip().replace("₹", "").replace(",", "").split()[0]),
                "Rating": None,
                "URL": "https://www.myntra.com" + link["href"] if link else None
            })
    return results
