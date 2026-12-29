from typing import TypedDict

from langgraph.graph import StateGraph, START, END


class GreetingState(TypedDict):
    name: str
    message: str


def generate_greeting(state: GreetingState) -> dict:
    print("Executing generate_greeting node...")

    return {
        "message": f"Hello {state['name']}! Welcome to LangGraph."
    }


builder = StateGraph(GreetingState)

builder.add_node("generate_greeting", generate_greeting)

builder.add_edge(START, "generate_greeting")
builder.add_edge("generate_greeting", END)

graph = builder.compile()

result = graph.invoke({
    "name": "Santhosh",
    "message": ""
})

print("\nFinal Result:")
print(result)