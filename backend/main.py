from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import os
from langgraph_agent import refund_agent

app = FastAPI(
    title="AI Customer Support Agent",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = os.path.join("data", "customers.db")
class RefundRequest(BaseModel):
    customer_id: int
    order_id: int

refund_history = []

@app.get("/")
def home():
    return {
        "message": "AI Customer Support Agent API Running"
    }


@app.get("/customers")
def get_customers():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM customers")

    rows = cursor.fetchall()

    conn.close()

    customers = []

    for row in rows:
        customers.append({
            "customer_id": row[0],
            "name": row[1],
            "membership": row[2],
            "total_orders": row[3],
            "refunds_last_6_months": row[4]
        })

    return customers

@app.get("/customer/{customer_id}")
def get_customer(customer_id: int):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM customers WHERE customer_id = ?",
        (customer_id,)
    )

    row = cursor.fetchone()

    conn.close()

    if not row:
        return {
            "error": "Customer not found"
        }

    return {
        "customer_id": row[0],
        "name": row[1],
        "membership": row[2],
        "total_orders": row[3],
        "refunds_last_6_months": row[4]
    }

@app.get("/orders")
def get_orders():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")

    rows = cursor.fetchall()

    conn.close()

    orders = []

    for row in rows:
        orders.append({
            "order_id": row[0],
            "customer_id": row[1],
            "product_name": row[2],
            "amount": row[3],
            "purchase_days_ago": row[4],
            "delivered": row[5],
            "damaged": row[6]
        })

    return orders

@app.get("/order/{order_id}")
def get_order(order_id: int):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM orders WHERE order_id = ?",
        (order_id,)
    )

    row = cursor.fetchone()

    conn.close()

    if not row:
        return {
            "error": "Order not found"
        }

    return {
        "order_id": row[0],
        "customer_id": row[1],
        "product_name": row[2],
        "amount": row[3],
        "purchase_days_ago": row[4],
        "delivered": row[5],
        "damaged": row[6]
    }

@app.post("/refund-request")
def refund_request(request: RefundRequest):

    result = refund_agent(
        request.customer_id,
        request.order_id
    )

    refund_history.append({
        "customer_id": request.customer_id,
        "order_id": request.order_id,
        "decision": result["decision"],
        "logs": result["logs"]
    })

    return result

@app.get("/refund-logs")
def get_refund_logs():
    return refund_history

