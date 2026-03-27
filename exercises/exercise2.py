from typing import TypedDict, List
from langgraph.graph import StateGraph

# 1. Define state
class State(TypedDict):
    name: str
    values: List[int]
    operation: str
    message: str

# 2. Node logic
def compute_node(state: State) -> State:
    values = state["values"]
    operation = state["operation"]
    name = state["name"]

    # Perform operation
    if operation == "+":
        result = sum(values)
    elif operation == "*":
        result = 1
        for v in values:
            result *= v
    else:
        result = "Invalid operation"

    message = f"Hi {name}, your answer is: {result}"

    return {
        **state,
        "message": message
    }

# 3. Build graph
builder = StateGraph(State)

builder.add_node("compute", compute_node)
builder.set_entry_point("compute")
builder.set_finish_point("compute")

graph = builder.compile()

# 4. Take user input
name = input("Enter your name: ")

values_input = input("Enter numbers separated by space (e.g. 1 2 3 4): ")
values = list(map(int, values_input.split()))

operation = input("Enter operation (+ or *): ")

# 5. Run graph
result = graph.invoke({
    "name": name,
    "values": values,
    "operation": operation,
    "message": ""
})

# 6. Output
print(result["message"])
