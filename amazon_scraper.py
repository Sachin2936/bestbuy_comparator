import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

def scrape_amazon(query):
    headers = {"User-Agent": UserAgent().random}
    url = f"https://www.amazon.in/s?k={query.replace(' ', '+')}"
    resp = requests.get(url, headers=headers)
    soup = BeautifulSoup(resp.content, "lxml")
    results = []
    for card in soup.select(".s-main-slot .s-result-item")[:5]:
        name = card.select_one("h2 span")
        price = card.select_one(".a-offscreen")
        rating = card.select_one(".a-icon-alt")
        link = card.select_one("h2 a")
        if name and price:
            results.append({
                "Website": "Amazon",
                "Product": name.get_text().strip(),
                "Price": float(price.get_text().replace("₹", "").replace(",", "").strip()),
                "Rating": rating.get_text().split()[0] if rating else None,
                "URL": "https://amazon.in" + link["href"] if link else None
            })
    return results
