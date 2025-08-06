import requests
from bs4 import BeautifulSoup

def scrape_nykaa(query):
    url = f"https://www.nykaa.com/search/result?q={query.replace(' ', '%20')}"
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(resp.content, "lxml")
    results = []
    for card in soup.select(".css-12egk0t")[:5]:
        title = card.select_one(".css-1jczs19")
        price = card.select_one(".css-1jczs19 ~ .css-0")
        link = card.select_one("a")
        if title and price:
            results.append({
                "Website": "Nykaa",
                "Product": title.get_text().strip(),
                "Price": float(price.get_text().replace("₹", "").replace(",", "").strip()),
                "Rating": None,
                "URL": link["href"]
            })
    return results
