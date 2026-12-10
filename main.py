from fetcher import fetch_shoes
from cleaner import clean_price
from database import create_table, insert_shoe, get_cheapest_shoes, view_all_shoes


def main():
    shoe_query = "Draco"

    create_table()
    raw_results = fetch_shoes(shoe_query)

    for item in raw_results:
        merchant = item.get("source")
        name = item.get("title")
        raw_price = item.get("price")

        price = clean_price(raw_price)

        if merchant and name and price is not None:
            insert_shoe(merchant, name, price)

    cheapest = get_cheapest_shoes(shoe_query)
    print(f"Top {len(cheapest)} cheapest deals for '{shoe_query}':")
    for id, name, price, merchant, time in cheapest:
        print(f"- ${price:.2f} | {merchant} | {name}")

    view = view_all_shoes()
    total_shoes = 0
    print(f"      --------------Inventory Format-----------------")
    print(f"           ID | Name | Price | Merchant | Time\n")
    print(f"      --------------Full Shoe Inventory--------------")
    for id, name, price, merchant, time in view:
        total_shoes += 1
        print(f"- {id} | {name} | ${price:.2f} | {merchant} | {time}")
    print(f"Total Shoes: {total_shoes}")

    


if __name__ == "__main__":
    main()
