from typing import TypedDict
from langgraph.graph import StateGraph

# 1. Define state
class State(TypedDict):
    name: str
    message: str

# 2. Node logic
def compliment_node(state: State) -> State:
    name = state["name"]

    compliment = f"{name}, you're doing an amazing job learning LangGraph!"

    return {
        **state,
        "message": state.get("message", "") + compliment
    }

# 3. Build graph
builder = StateGraph(State)

builder.add_node("compliment", compliment_node)
builder.set_entry_point("compliment")
builder.set_finish_point("compliment")

graph = builder.compile()

# 4. Take user input
name = input("Enter your name: ")

# 5. Run graph
result = graph.invoke({
    "name": name,
    "message": ""
})

# 6. Output
print(result["message"])
