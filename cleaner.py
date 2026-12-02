
def clean_price(raw_price):
    if not raw_price:
        return None
    
    clean_price = str(raw_price)
    cleaned_price = clean_price.replace("$", "").replace(",", "")
    if "-" in cleaned_price:
        cleaned_price = cleaned_price.split('-', 1)
        cleaned_price = cleaned_price[0]
    try:
        cleaned_price = float(cleaned_price)
    except ValueError:
        return None
    if cleaned_price <= 0:
        return None
    
    return cleaned_price

if __name__ == "__main__":
    print(clean_price("$115.00"))




