import os
import requests
from dotenv import load_dotenv

load_dotenv()

def fetch_shoes(query):
    api_key = os.getenv("SERPAPI_KEY") # Connections to SerpApi throguh API key

    if not api_key:
        raise ValueError("The SERPAPI_KEY is not found!") # Raises an error if there is no specificed API key

    url = "https://serpapi.com/search"
    params = {
        "engine": "google_shopping",
        "q": query,
        "api_key": api_key,
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    return data.get("shopping_results", []) # Returns the results of the query

if __name__ == "__main__":
    results = fetch_shoes("Air Jordan 1")
    print(f"Found {len(results)} results")
    if results:
        print(results[0])
