import sqlite3


def create_table():
    conn = sqlite3.connect("shoes.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS shoes (id INTEGER PRIMARY KEY, name TEXT, price REAL, merchant TEXT, time TEXT DEFAULT (strftime('%Y-%m-%d %I:%M:%S %p', 'now', 'localtime')))")
    conn.commit()
    conn.close()

def insert_shoe(merchant, name, price):
    conn = sqlite3.connect("shoes.db")        
    cursor = conn.cursor()
    cursor.execute("SELECT price FROM shoes WHERE merchant = ? AND name = ? ORDER BY id DESC LIMIT 1", (merchant, name))
    recent_price = cursor.fetchone()
    if (recent_price is None) or (recent_price[0] != price):
        cursor.execute("INSERT INTO shoes (merchant, name, price) VALUES (?,?,?)", (merchant, name, price))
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
    insert_shoe("John's Test", "Draco Slides", 43.99)
    insert_shoe("John's Test", "Draco Slides", 40.99)
    print(view_all_shoes())

