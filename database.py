import sqlite3


def create_table(): # Creates a new table in the shoes database if the table is different
    conn = sqlite3.connect("shoes.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS shoes (id INTEGER PRIMARY KEY, name TEXT, price REAL, merchant TEXT, time TEXT DEFAULT (strftime('%Y-%m-%d %I:%M:%S %p', 'now', 'localtime')))")
    conn.commit()
    conn.close()

def insert_shoe(merchant, name, price): # Inserts a shoe listing into the database
    conn = sqlite3.connect("shoes.db")        
    cursor = conn.cursor()
    cursor.execute("SELECT price FROM shoes WHERE merchant = ? AND name = ? ORDER BY id DESC LIMIT 1", (merchant, name))
    recent_price = cursor.fetchone()
    if (recent_price is None) or (recent_price[0] != price):
        cursor.execute("INSERT INTO shoes (merchant, name, price) VALUES (?,?,?)", (merchant, name, price))
    conn.commit()                            
    conn.close()

def delete_shoe(merchant, name, price): # Deletes a shoe listing from the database
    conn = sqlite3.connect("shoes.db") 
    cursor = conn.cursor()
    cursor.execute("DELETE FROM shoes WHERE merchant = ? AND name = ? AND price = ?", (merchant, name, price))
    conn.commit()                            
    conn.close()

def view_all_shoes():
    conn = sqlite3.connect("shoes.db") # Shows every single shoe listing in the datebase ordered by ID and when they entered the databse       
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM shoes ORDER BY id ASC")
    rows = cursor.fetchall()
    conn.close()
    return rows                      
      

 
def get_cheapest_shoes(shoe_name): # Shows the top 5 cheapest shoes in the database
    conn = sqlite3.connect("shoes.db")
    cursor = conn.cursor()
    cursor.execute(
        """
        WITH LatestShoe AS (
            SELECT
                id,
                name,
                price,
                merchant,
                time,
                ROW_NUMBER() OVER (PARTITION BY merchant, name ORDER BY id DESC) AS row_num
            FROM shoes
        )
        SELECT id, name, price, merchant, time
        FROM LatestShoe
        WHERE row_num = 1 AND name LIKE ?
        ORDER BY price ASC
        LIMIT 5
        """,
        (f"%{shoe_name}%",),
    )
    rows = cursor.fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
    print(view_all_shoes())

