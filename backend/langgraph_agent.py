from typing import TypedDict
from langgraph.graph import StateGraph, END
from agent import (
    validate_customer,
    validate_order,
    check_refund_policy,
)

class RefundState(TypedDict):
    customer_id: int
    order_id: int
    customer: object
    order: object
    logs: list
    result: dict


def customer_node(state):
    customer = validate_customer(state["customer_id"])

    if not customer:
        state["logs"].append("Customer lookup failed")

        state["result"] = {
            "decision": "rejected",
            "reason": "Customer not found",
            "logs": state["logs"]
        }

        return state

    state["customer"] = customer
    state["logs"].append(
        "Customer validation tool executed"
    )
    state["customer"] = customer

    return state


def order_node(state):
    order = validate_order(state["order_id"])

    if not order:
        state["logs"].append("Order lookup failed")

        state["result"] = {
            "decision": "rejected",
            "reason": "Order not found",
            "logs": state["logs"]
        }

        return state

    state["order"] = order

    state["logs"].append(
        "Order validation tool executed"
    )
    state["order"] = order

    return state

def policy_node(state):

    print("========== POLICY NODE ==========")
    print("CUSTOMER =", state.get("customer"))
    print("ORDER =", state.get("order"))

    if state.get("customer") is None:
        state["result"] = {
            "decision": "rejected",
            "reason": "Customer missing in state",
            "logs": state["logs"]
        }
        return state

    if state.get("order") is None:
        state["result"] = {
            "decision": "rejected",
            "reason": "Order missing in state",
            "logs": state["logs"]
        }
        return state

    state["logs"].append(
        "Refund policy tool executed"
    )

    state["result"] = check_refund_policy(
        state["customer"],
        state["order"],
        state["logs"]
    )

    return state

workflow = StateGraph(RefundState)

workflow.add_node(
    "customer_validation",
    customer_node
)

workflow.add_node(
    "order_validation",
    order_node
)

workflow.add_node(
    "policy_validation",
    policy_node
)

workflow.set_entry_point(
    "customer_validation"
)

workflow.add_edge(
    "customer_validation",
    "order_validation"
)

workflow.add_edge(
    "order_validation",
    "policy_validation"
)

workflow.add_edge(
    "policy_validation",
    END
)

graph = workflow.compile()


def refund_agent(customer_id, order_id):

    state = {
        "customer_id": customer_id,
        "order_id": order_id,
        "customer": None,
        "order": None,
        "logs": [],
        "result": None,
    }

    final_state = graph.invoke(state)

    return final_state["result"]