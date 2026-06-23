import sqlite3
import os

DB_PATH = os.path.join("data", "customers.db")

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

cursor.execute("SELECT * FROM customers")

customers = cursor.fetchall()

for customer in customers:
    print(customer)

conn.close()