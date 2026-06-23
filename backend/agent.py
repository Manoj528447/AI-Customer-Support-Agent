import sqlite3
import os

DB_PATH = os.path.join("data", "customers.db")


def validate_customer(customer_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM customers WHERE customer_id=?",
        (customer_id,)
    )

    customer = cursor.fetchone()

    conn.close()

    return customer


def validate_order(order_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM orders WHERE order_id=?",
        (order_id,)
    )

    order = cursor.fetchone()

    conn.close()

    return order


def check_refund_policy(customer, order, logs):

    purchase_days = order[4]
    amount = order[3]
    damaged = order[6]

    refunds_count = customer[4]
    membership = customer[2]

    if purchase_days > 30:
        logs.append(
            f"Order purchased {purchase_days} days ago"
        )

        return {
            "decision": "rejected",
            "reason": f"Purchased {purchase_days} days ago",
            "logs": logs
        }

    if damaged == 1:
        logs.append("Product marked damaged")

        return {
            "decision": "rejected",
            "reason": "Product is damaged",
            "logs": logs
        }

    if amount > 1000:
        logs.append(
            f"Order amount = ${amount}"
        )

        return {
            "decision": "manual_review",
            "reason": "Refund amount exceeds $1000",
            "logs": logs
        }

    if refunds_count > 3 and membership != "Gold":
        logs.append(
            f"Refund count = {refunds_count}"
        )

        return {
            "decision": "rejected",
            "reason": "Too many refunds in last 6 months",
            "logs": logs
        }

    return {
        "decision": "approved",
        "reason": "Refund policy satisfied",
        "logs": logs
    }