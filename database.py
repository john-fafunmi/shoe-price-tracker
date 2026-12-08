import sqlite3


def create_table():
    conn = sqlite3.connect("shoes.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS shoes (id INTEGER PRIMARY KEY, name TEXT, price REAL, merchant TEXT, time TEXT DEFAULT (strftime('%Y-%m-%d %I:%M:%S %p', 'now', 'localtime')), UNIQUE(merchant, name, price))")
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
    cursor.execute("SELECT * FROM shoes ORDER BY id ASC")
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
    insert_shoe("eBay", "Air Jordan 1s", 120.99)
    print(view_all_shoes())

