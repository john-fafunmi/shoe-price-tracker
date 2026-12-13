
def clean_price(raw_price):
    if not raw_price: # Returns nothing if there is no raw price
        return None 
    
    clean_price = str(raw_price) # Transforms the price into a string for uniformity
    cleaned_price = clean_price.replace("$", "").replace(",", "") # Removes the '$' and ',' from the API string
    if "-" in cleaned_price:
        cleaned_price = cleaned_price.split('-', 1) # Removes the '-' from the API String
        cleaned_price = cleaned_price[0]
    try:
        cleaned_price = float(cleaned_price) # Turns the price into a float 
    except ValueError:
        return None
    if cleaned_price <= 0: # If the clean price is less than 0 it returns None so that negative numbers dont get through
        return None 
    
    return cleaned_price

if __name__ == "__main__":
    print(clean_price("$115.00"))




