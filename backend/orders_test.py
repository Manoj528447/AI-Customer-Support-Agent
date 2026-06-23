import sqlite3
import os

DB_PATH = os.path.join("data", "customers.db")

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

cursor.execute("SELECT * FROM orders")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()