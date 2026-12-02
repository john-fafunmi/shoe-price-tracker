import sqlite3


def create_table():
    conn = sqlite3.connect("shoes.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS shoes (merchant TEXT, name TEXT, price REAL, UNIQUE(merchant, name, price))")
    conn.commit()
    conn.close()

def insert_shoe(merchant, name, price):
    conn = sqlite3.connect("shoes.db")        
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO shoes (merchant, name, price) VALUES (?,?,?)", (merchant, name, price))
    conn.commit()                            
    conn.close()

def delete_shoe(merchant, name, price):
    conn = sqlite3.connect("shoes.db")        
    cursor = conn.cursor()
    cursor.execute("DELETE FROM shoes WHERE merchant = ? AND name = ? AND price = ?", (merchant, name, price))
    conn.commit()                            
    conn.close()

def view_all_shoes():
    conn = sqlite3.connect("shoes.db")        
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM shoes ORDER BY price ASC")
    rows = cursor.fetchall()
    conn.close()
    return rows                         
      


def get_cheapest_shoes(shoe_name):
    conn = sqlite3.connect("shoes.db")        
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM shoes WHERE name LIKE ? ORDER BY price ASC LIMIT 5", (f"%{shoe_name}%",))
    rows = cursor.fetchall()                            
    conn.close()
    return rows

if __name__ == "__main__":
    create_table()
    insert_shoe("StockX", "Nike Dunk Low", 130.00)
    insert_shoe("GOAT", "Nike Dunk Low", 95.50)
    results = get_cheapest_shoes("Jordan")
    print(results)
    print(view_all_shoes())

