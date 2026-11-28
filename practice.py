import sqlite3

conn = sqlite3.connect("test.db")        
cursor = conn.cursor()                   

cursor.execute("CREATE TABLE IF NOT EXISTS users (name TEXT)")   
cursor.execute("INSERT INTO users VALUES ('John')")              

conn.commit()                            
conn.close()              
