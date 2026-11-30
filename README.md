# Shoe Price Tracker

A simple Python script that fetches live shoe prices from an API, stores them in a local SQLite database, and prints out the cheapest available deals.

## Why I Built This
I built this project to bridge the gap between writing single-file tutorial scripts and building multi-file applications. My main goal was to practice separating responsibilities across different Python modules—connecting an external API, cleaning raw data, and persisting records into a SQL database—while keeping the main entry point clean.

## How It Works
1. **Fetch:** Queries a shopping API for a specific shoe model and retrieves raw listing data.
2. **Clean & Validate:** Extracts the merchant, product name, and price, converting price strings into usable numbers.
3. **Store:** Saves valid listings into a local SQLite database (`shoes.db`).
4. **Query:** Runs a SQL query to sort the saved listings and print the cheapest deals.

## Project Structure
* `main.py` — Entry point that orchestrates the flow from fetching data to displaying results.
* `database.py` — Handles SQLite connection, table creation, data insertion, and price queries.
* *(Add your fetcher/cleaner file names here, e.g., `scraper.py` or `api.py`)* — Fetches raw shoe data from the API and cleans price formats.

## Setup & Usage
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd shoe-price-tracker
   ```
2. Install dependencies (if applicable, e.g., `requests`):
   ```bash
   pip install -r requirements.txt
   ```
3. Add your API key (if required) and run the script:
   ```bash
   python main.py
   ```

## Next Steps
* Track `in_stock` status so sold-out historical prices don't skew current cheapest deals.
* Add support for querying a list of multiple shoe models at once.
