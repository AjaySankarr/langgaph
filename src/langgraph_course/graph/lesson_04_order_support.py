from typing import TypedDict


class OrderSupportState(TypedDict):
    customer_question: str
    order_id: str
    order_status: str
    payment_status: str
    response: str

ORDERS_DB = {
    "ORD1001": {
        "order_status": "shipped",
        "payment_status": "completed"
    },
    "ORD1002": {
        "order_status": "processing",
        "payment_status": "completed"
    },
    "ORD1003": {
        "order_status": "pending",
        "payment_status": "pending"
    }
}

def understand_query(state: OrderSupportState):
    print("\n[Node 1] Understanding customer query...")

    question = state["customer_question"]

    order_id = ""

    for word in question.split():
        if word.startswith("ORD"):
            order_id = word.strip(".,!?")

    print("Identified Order ID:", order_id)

    return {
        "order_id": order_id
    }

def fetch_order(state: OrderSupportState):
    print("\n[Node 2] Fetching order details...")

    order_id = state["order_id"]

    order = ORDERS_DB.get(order_id)

    if not order:
        return {
            "order_status": "not_found",
            "payment_status": "unknown"
        }

    print("Order Status:", order["order_status"])

    return {
        "order_status": order["order_status"]
    }

def check_payment(state: OrderSupportState):
    print("\n[Node 3] Checking payment status...")

    order_id = state["order_id"]

    order = ORDERS_DB.get(order_id)

    if not order:
        return {
            "payment_status": "unknown"
        }

    print("Payment Status:", order["payment_status"])

    return {
        "payment_status": order["payment_status"]
    }

def generate_response(state: OrderSupportState):
    print("\n[Node 4] Generating customer response...")

    order_id = state["order_id"]
    order_status = state["order_status"]
    payment_status = state["payment_status"]

    if order_status == "not_found":
        response = f"Sorry, we couldn't find order {order_id}."

    else:
        response = (
            f"Your order {order_id} is currently "
            f"{order_status}. "
            f"Your payment status is {payment_status}."
        )

    return {
        "response": response
    }

from langgraph.graph import StateGraph, START, END

builder = StateGraph(OrderSupportState)

#Register all four nodes:
builder.add_node("understand_query", understand_query)

builder.add_node("fetch_order", fetch_order)

builder.add_node("check_payment", check_payment)

builder.add_node("generate_response", generate_response)

#Connect the nodes:
builder.add_edge(START, "understand_query")

builder.add_edge("understand_query", "fetch_order")

builder.add_edge("fetch_order", "check_payment")

builder.add_edge("check_payment", "generate_response")

builder.add_edge("generate_response", END)

#Compile the graph:
graph = builder.compile()


result = graph.invoke({
    "customer_question": "Where is my order ORD1003?",
    "order_id": "",
    "order_status": "",
    "payment_status": "",
    "response": ""
})

print("\n========== FINAL RESPONSE ==========")

print(result["response"])

print("\n========== GRAPH STRUCTURE ==========")

print(graph.get_graph().draw_mermaid())