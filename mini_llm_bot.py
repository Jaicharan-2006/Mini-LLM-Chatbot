from ddgs import DDGS
import requests
from bs4 import BeautifulSoup


# -------------------------
# Search the web
# -------------------------
def search_web(query):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
            return results
    except Exception as e:
        print("Search error:", e)
        return []


# -------------------------
# Fetch webpage content safely
# -------------------------
def fetch_text(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")

        return soup.get_text(separator=" ", strip=True)[:1000]

    except Exception as e:
        print("Fetch error:", e)
        return ""


# -------------------------
# Main answer function
# -------------------------
def get_answer(query):
    results = search_web(query)

    if not results:
        return "No results found."

    first_result = results[0]
    link = first_result.get("href")

    if not link:
        return first_result.get("body", "No description available.")

    content = fetch_text(link)

    if content:
        return content
    else:
        return first_result.get("body", "No description available.")