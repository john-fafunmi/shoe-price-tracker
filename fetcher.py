import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("SERPAPI_KEY")

if not api_key:
    raise ValueError("The SERPAPI_KEY is not found!")

url = "https://serpapi.com/search"
params = {
    "engine": "google_shopping",
    "q": "Nike Dunk Low",
    "api_key": api_key,
}

response = requests.get(url, params=params, timeout=10)
response.raise_for_status()

data = response.json()
results = data.get("shopping_results", [])
print(f"Found {len(results)} results")
if results:
    print(results[0])
