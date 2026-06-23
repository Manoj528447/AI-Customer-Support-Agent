# AI Customer Support Agent

GitHub Repository
https://github.com/Manoj528447/AI-Customer-Support-Agent

Loom Video – Part 1 (Live Demo):
https://www.loom.com/share/9412418ee4314a50a74a1f19220eda65

Loom Video – Part 2 (Code Walkthrough & Architecture):
https://www.loom.com/share/e26d63f6f2aa45459ea734c5c4d756b3  

## Overview

AI Customer Support Agent is a full-stack web application that automates e-commerce refund request processing using a LangGraph-based agent workflow.

The system validates customer information, order details, and refund policies through multiple tools before generating a final decision. Every action performed by the agent is captured through reasoning logs, providing complete transparency into the decision-making process.

### Key Features

- LangGraph Agent Workflow
- FastAPI Backend
- SQLite Database
- React Frontend
- Voice Input Support
- Customer Chat Interface
- Admin Dashboard
- Real-Time Reasoning Logs

---

## Features

### AI Agent Workflow

The application uses LangGraph to orchestrate a multi-step refund validation process.

#### Agent Flow

Refund Request

↓

Customer Validation Tool

↓

Order Validation Tool

↓

Refund Policy Validation Tool

↓

Final Decision

The agent dynamically executes tools and determines whether a refund should be approved, rejected, or sent for manual review.

---

### Customer Validation Tool

Validates whether the customer exists in the CRM database.

Outputs:

- Customer Found
- Customer Not Found

---

### Order Validation Tool

Validates whether the submitted order exists.

Outputs:

- Order Found
- Order Not Found

---

### Refund Policy Validation Tool

Evaluates business refund policies using customer and order data.

#### Rule 1: Refund Window

Reject requests where purchase age exceeds 30 days.

#### Rule 2: Product Condition

Reject requests for damaged products.

#### Rule 3: High Value Orders

Orders exceeding $1000 require manual review.

#### Rule 4: Refund Abuse Detection

Reject customers with excessive refund history unless they hold Gold membership status.

#### Rule 5: Approval

Approve requests that satisfy all refund policies.

---

## Voice Input Support

The frontend supports voice-based refund requests using the browser Speech Recognition API.

Example:

Customer 1 Order 101

The system automatically extracts:

- Customer ID
- Order ID

and submits the refund request.

---

## Customer Chat Interface

The application includes a chat-style customer support experience.

The chat displays:

### Customer Message

Refund request submitted

### Agent Response

Decision: Approved

Reason: Refund policy satisfied

---

## Admin Dashboard

The Admin Dashboard provides real-time visibility into agent activity.

### Dashboard Metrics

- Total Requests
- Approved Requests
- Rejected Requests
- Manual Reviews

### Request History

Displays:

- Customer ID
- Order ID
- Decision

### Agent Reasoning Logs

Displays detailed execution traces showing:

- Customer validation
- Order validation
- Policy validation
- Decision reasoning

---

## Technology Stack

### Backend

- Python
- FastAPI
- LangGraph
- SQLite

### Frontend

- React
- Vite

### Voice Processing

- Web Speech API
- Browser Speech Recognition

---

## Project Structure

ai-customer-support-agent/

backend/
- main.py
- agent.py
- langgraph_agent.py
- requirements.txt
- data/
  - customers.db

frontend/
- package.json
- src/
  - App.jsx
  - AdminDashboard.jsx
  - ChatWindow.jsx
  - ChatMessage.jsx
  - App.css

README.md

---

## LangGraph Agent Architecture

### Node 1: Customer Validation

Tool Executed:

validate_customer()

Responsibilities:

- Lookup customer
- Verify customer exists

### Node 2: Order Validation

Tool Executed:

validate_order()

Responsibilities:

- Lookup order
- Verify order exists

### Node 3: Refund Policy Validation

Tool Executed:

check_refund_policy()

Responsibilities:

- Evaluate refund rules
- Determine final decision

### Final Output

{
  "decision": "approved",
  "reason": "Refund policy satisfied",
  "logs": [
    "Customer validation tool executed",
    "Order validation tool executed",
    "Refund policy tool executed"
  ]
}

---

## API Endpoints

### Health Check

GET /

### Get Customers

GET /customers

### Get Customer By ID

GET /customer/{id}

### Get Orders

GET /orders

### Get Order By ID

GET /order/{id}

### Process Refund Request

POST /refund-request

Request:

{
  "customer_id": 1,
  "order_id": 101
}

### Get Refund Logs

GET /refund-logs

---

## Installation

### Clone Repository

git clone https://github.com/Manoj528447/AI-Customer-Support-Agent

cd ai-customer-support-agent

### Backend Setup

cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn main:app --reload

Backend URL:

http://127.0.0.1:8000

### Frontend Setup

cd frontend

npm install

npm run dev

Frontend URL:

http://localhost:5173

---

## Sample Test Cases

### Approved Refund

Customer ID: 1

Order ID: 101

Expected Result: Approved

### Manual Review

Customer ID: 2

Order ID: 102

Expected Result: Manual Review

### Rejected Refund

Customer ID: 4

Order ID: 104

Expected Result: Rejected

---

## Future Improvements

- OpenAI Realtime API or ElevenLabs integration for conversational voice support.
- Email notifications for refund decisions.
- Multi-agent workflow for fraud detection and customer support escalation.
- Authentication and role-based access control for administrators.
- Docker-based deployment and cloud hosting support.
- Integration with external CRM and order management systems.

---

## Author

Manoj Prasad

manugms72@gmail.com