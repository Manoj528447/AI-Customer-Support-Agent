import sqlite3
import os

DB_PATH = os.path.join("data", "customers.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers(
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    membership TEXT,
    total_orders INTEGER,
    refunds_last_6_months INTEGER
)
""")

# Orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_name TEXT,
    amount REAL,
    purchase_days_ago INTEGER,
    delivered INTEGER,
    damaged INTEGER,
    FOREIGN KEY(customer_id)
    REFERENCES customers(customer_id)
)
""")

# Clear old data
cursor.execute("DELETE FROM customers")
cursor.execute("DELETE FROM orders")

customers = [
    (1,"John","Gold",15,0),
    (2,"Sarah","Silver",8,1),
    (3,"Mike","Gold",22,0),
    (4,"Emma","Bronze",4,3),
    (5,"David","Gold",18,1),
    (6,"Sophia","Silver",7,0),
    (7,"Daniel","Bronze",3,2),
    (8,"Olivia","Gold",25,0),
    (9,"James","Silver",10,1),
    (10,"Ava","Bronze",5,2),
    (11,"William","Gold",19,0),
    (12,"Mia","Silver",12,1),
    (13,"Benjamin","Bronze",6,4),
    (14,"Charlotte","Gold",30,0),
    (15,"Lucas","Silver",9,1)
]

orders = [
    (101,1,"Headphones",150,10,1,0),
    (102,2,"Laptop",1200,5,1,0),
    (103,3,"Monitor",300,20,1,0),
    (104,4,"Keyboard",100,35,1,0),
    (105,5,"Mouse",50,12,1,1),
    (106,6,"Phone",800,8,1,0),
    (107,7,"Tablet",450,60,1,0),
    (108,8,"Camera",900,15,1,0),
    (109,9,"Speaker",200,7,1,0),
    (110,10,"SSD",180,40,1,0)
]

cursor.executemany(
    "INSERT INTO customers VALUES (?,?,?,?,?)",
    customers
)

cursor.executemany(
    "INSERT INTO orders VALUES (?,?,?,?,?,?,?)",
    orders
)

conn.commit()

print("Database Created Successfully")

conn.close()