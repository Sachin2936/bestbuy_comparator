import os
import requests
import json
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from pydantic import BaseModel

# --- ENV SETUP ---
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# --- DATA MODEL ---
class Product(BaseModel):
    title: str
    price: str
    rating: str | None = None
    seller: str | None = None
    availability: str | None = None

# --- GEMINI PROMPT ---
def build_prompt(html_chunk: str):
    return f"""
You are an intelligent data extractor. Analyze the following HTML content and extract product information.

Return structured JSON like this:
{{
  "title": "...",
  "price": "...",
  "rating": "...",
  "seller": "...",
  "availability": "..."
}}

HTML:
{html_chunk}
"""

# --- GEMINI API CALL ---
def send_to_gemini(prompt: str) -> str:
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"
    headers = {"Content-Type": "application/json"}
    payload = {"contents": [{"parts": [{"text": prompt}]}]}

    response = requests.post(f"{url}?key={API_KEY}", headers=headers, json=payload)
    response.raise_for_status()
    return response.json()['candidates'][0]['content']['parts'][0]['text']

# --- SMART HTML FILTER ---
def is_product_block(tag) -> bool:
    html = tag.get_text(separator=" ").strip().lower()
    return "₹" in html and any(word in html for word in ["buy", "delivery", "offer", "review", "sold", "seller"])

# --- MAIN FUNCTION ---
def scrape_flipkart(url: str):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    print(f"🔍 Scraping Flipkart URL: {url}")
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    all_divs = soup.find_all("div")
    filtered = [tag for tag in all_divs if is_product_block(tag)]
    print(f"🧱 Filtered {len(filtered)} potential product blocks.")

    for idx, tag in enumerate(filtered[:10]):  # limit to 10 chunks
        html_chunk = str(tag)
        prompt = build_prompt(html_chunk)
        try:
            result = send_to_gemini(prompt)
            data = json.loads(result)
            item = Product(**data)
            return item
        except Exception as e:
            print(f"❌ Error on product {idx+1}: {e}")

# --- RUN ---
if __name__ == "__main__":
    flipkart_url = "https://www.flipkart.com/search?q=smartphone"
    scrape_flipkart(flipkart_url)
