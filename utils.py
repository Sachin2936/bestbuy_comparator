from amazon_scraper import scrape_amazon
from flipkart_scraper import scrape_flipkart
from myntra_scraper import scrape_myntra
from nykaa_scraper import scrape_nykaa

def get_all_prices(query):
    all_results = []
    all_results.extend(scrape_amazon(query))
    all_results.extend(scrape_flipkart(query))
    all_results.extend(scrape_myntra(query))
    all_results.extend(scrape_nykaa(query))
    return sorted(all_results, key=lambda x: x["Price"])
