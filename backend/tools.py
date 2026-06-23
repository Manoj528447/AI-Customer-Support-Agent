import sqlite3

DB_PATH = "customer_support.db"


def get_customer(customer_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM customers WHERE customer_id=?",
        (customer_id,)
    )

    customer = cursor.fetchone()
    conn.close()

    return customer


def get_order(order_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM orders WHERE order_id=?",
        (order_id,)
    )

    order = cursor.fetchone()
    conn.close()

    return order