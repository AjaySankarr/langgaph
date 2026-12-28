# Lesson 1: Introduction to LangGraph

## 1. What is LangGraph?

LangGraph is a framework for building stateful, controllable, multi-step AI workflows and agents.

It represents an application as a graph containing:

- **Nodes:** Individual processing steps.
- **Edges:** Connections that define execution flow.
- **State:** Shared data maintained throughout graph execution.

LangGraph is useful when an AI application needs conditional decisions, loops, tool execution, persistence, human approval, or multiple agents working together.

## 2. Why do we need LangGraph?

Consider a fintech application.

A customer asks:

"I transferred ₹5,000 yesterday, but the amount hasn't reached the recipient."

The application may need to:

1. Understand the customer's question.
2. Identify the transaction ID.
3. Fetch transaction details from PostgreSQL.
4. Check the payment provider's status.
5. Decide whether to respond or escalate the issue.
6. Generate a response.

This is a multi-step workflow. LangGraph helps organize these steps and control how execution moves between them.

## 3. LangChain vs LangGraph

| LangChain | LangGraph |
|---|---|
| Provides components for building LLM applications. | Provides graph-based workflow orchestration. |
| Includes models, prompts, tools, and chains. | Includes nodes, edges, state, and graph execution. |
| Useful for composing LLM operations. | Useful for controlling complex, stateful workflows. |
| Can be used inside LangGraph nodes. | Can orchestrate LangChain components. |

They are complementary rather than competing frameworks.

## 4. Core concepts

### Nodes

A node is an individual operation in a graph.

Examples:
- Calling an LLM.
- Fetching transaction information.
- Calling an external API.
- Validating user input.
- Generating a response.

A node is commonly implemented as a Python function that receives state and returns a partial state update.

### Edges

An edge defines the execution flow between nodes.

Examples:
- `understand_query → fetch_transaction`
- `fetch_transaction → generate_response`

Conditional edges allow the graph to choose the next node based on the current state.

### State

State stores the data shared across graph execution.

For example:

```python
from typing import TypedDict

class TransactionState(TypedDict):
    question: str
    transaction_id: str
    transaction_status: str
    response: str
```

Each node can read relevant state values and return updates.

### Graph

A graph represents the complete workflow: its nodes, edges, state schema, and execution paths.

## 5. Important LangGraph components

- `StateGraph`: Creates a graph using a state schema.
- `START`: Entry point of graph execution.
- `END`: Indicates completion of graph execution.
- `add_node()`: Registers a node.
- `add_edge()`: Connects two nodes.
- `compile()`: Prepares the graph for execution.
- `invoke()`: Executes the graph with an input state.

## 6. Practical example: Transaction support workflow

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class TransactionState(TypedDict):
    question: str
    transaction_id: str
    transaction_status: str
    response: str

def understand_query(state: TransactionState):
    return {
        "transaction_id": "TXN123"
    }

def fetch_transaction(state: TransactionState):
    # In a real application, fetch this from PostgreSQL.
    return {
        "transaction_status": "pending"
    }

def generate_response(state: TransactionState):
    return {
        "response": (
            f"Your transaction {state['transaction_id']} "
            f"is currently {state['transaction_status']}."
        )
    }

builder = StateGraph(TransactionState)

builder.add_node("understand_query", understand_query)
builder.add_node("fetch_transaction", fetch_transaction)
builder.add_node("generate_response", generate_response)

builder.add_edge(START, "understand_query")
builder.add_edge("understand_query", "fetch_transaction")
builder.add_edge("fetch_transaction", "generate_response")
builder.add_edge("generate_response", END)

graph = builder.compile()

result = graph.invoke({
    "question": "I transferred ₹5,000 yesterday, but it hasn't reached the recipient.",
    "transaction_id": "",
    "transaction_status": "",
    "response": ""
})

print(result)
```

Expected response field:

```text
Your transaction TXN123 is currently pending.
```

## 7. Graph execution flow

```text
START
  |
  v
understand_query
  |
  v
fetch_transaction
  |
  v
generate_response
  |
  v
END
```

## 8. Important takeaways

1. LangGraph organizes an application into a graph.
2. Nodes perform individual processing operations.
3. Edges control the execution flow.
4. State stores information shared between nodes.
5. Conditional edges support dynamic routing.
6. `compile()` prepares a graph for execution.
7. `invoke()` executes the compiled graph.
8. LangChain components can be integrated into LangGraph nodes.

## 9. Interview questions

**Q1. What is LangGraph?**

A framework for building stateful, graph-based AI workflows and agents.

**Q2. What is a node?**

An individual processing step in a graph.

**Q3. What is an edge?**

A connection that defines how execution moves between nodes.

**Q4. What is state?**

Shared data that nodes can read and update during graph execution.

**Q5. Why do we use `compile()`?**

To prepare the graph for execution and obtain a runnable graph.

**Q6. Can a node be a normal Python function?**

Yes. A node can be a normal Python function, an async function, or an operation involving an LLM, database, or API.

**Q7. Can LangChain and LangGraph be used together?**

Yes. LangChain models and tools can be used inside LangGraph nodes.

