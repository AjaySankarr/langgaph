
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define State
class TransactionState(TypedDict):
    question: str
    transaction_id: str
    transaction_status: str
    response: str


# 2. Define Nodes
def understand_query(state: TransactionState):
    print("Understanding customer query...")

    question = state["question"]
    transaction_id = question.split()[-1]

    return {
        "transaction_id": transaction_id
    }


def fetch_transaction(state: TransactionState):
    print("Fetching transaction details...")

    transaction_id = state["transaction_id"]
    print(f"Fetching transaction: {transaction_id}")

    return {
        "transaction_status": "pending"
    }


def generate_response(state: TransactionState):
    print("Generating final response...")

    status = state["transaction_status"]

    return {
        "response": f"Your transaction is currently {status}."
    }


# 3. Create Graph
graph_builder = StateGraph(TransactionState)


# 4. Register Nodes
graph_builder.add_node("understand_query", understand_query)
graph_builder.add_node("fetch_transaction", fetch_transaction)
graph_builder.add_node("generate_response", generate_response)


# 5. Connect Nodes
graph_builder.add_edge(START, "understand_query")
graph_builder.add_edge("understand_query", "fetch_transaction")
graph_builder.add_edge("fetch_transaction", "generate_response")
graph_builder.add_edge("generate_response", END)


# 6. Compile Graph
graph = graph_builder.compile()


# 7. Execute Graph
initial_state = {
    "question": "Check my transaction TXN123",
    "transaction_id": "",
    "transaction_status": "",
    "response": ""
}

result = graph.invoke(initial_state)

print("\nFinal Result:")
print(result)
