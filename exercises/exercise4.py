from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# ------------------------
# 1. Define state
# ------------------------
class AgentState(TypedDict):
    number1: int
    operation: str
    number2: int
    finalNumber: int
    number3: int
    operation2: str
    number4: int
    finalNumber2: int

# ------------------------
# 2. First computation nodes
# ------------------------
def adder(state: AgentState) -> AgentState:
    print("Adder running...")
    state["finalNumber"] = state["number1"] + state["number2"]
    return state

def subtractor(state: AgentState) -> AgentState:
    print("Subtractor running...")
    state["finalNumber"] = state["number1"] - state["number2"]
    return state

# ------------------------
# 3. First router logic
# ------------------------
def decide_next_node(state: AgentState) -> str:
    if state["operation"] == "+":
        return "addition_operation"
    elif state["operation"] == "-":
        return "subtraction_operation"

# ------------------------
# 4. Second computation nodes
# ------------------------
def adder2(state: AgentState) -> AgentState:
    print("Adder2 running...")
    state["finalNumber2"] = state["number3"] + state["number4"]
    return state

def subtractor2(state: AgentState) -> AgentState:
    print("Subtractor2 running...")
    state["finalNumber2"] = state["number3"] - state["number4"]
    return state

# ------------------------
# 5. Second router logic
# ------------------------
def decide_next_node2(state: AgentState) -> str:
    if state["operation2"] == "+":
        return "addition_operation2"
    elif state["operation2"] == "-":
        return "subtraction_operation2"

# ------------------------
# 6. Build graph
# ------------------------
builder = StateGraph(AgentState)

# Router nodes (pass-through)
builder.add_node("router", lambda state: state)
builder.add_node("router2", lambda state: state)

# Computation nodes
builder.add_node("add_node", adder)
builder.add_node("subtract_node", subtractor)
builder.add_node("add_node2", adder2)
builder.add_node("subtract_node2", subtractor2)

# Start → router
builder.add_edge(START, "router")

# First routing
builder.add_conditional_edges(
    "router",
    decide_next_node,
    {
        "addition_operation": "add_node",
        "subtraction_operation": "subtract_node"
    }
)

# Move to second router
builder.add_edge("add_node", "router2")
builder.add_edge("subtract_node", "router2")

# Second routing
builder.add_conditional_edges(
    "router2",
    decide_next_node2,
    {
        "addition_operation2": "add_node2",
        "subtraction_operation2": "subtract_node2"
    }
)

# End
builder.add_edge("add_node2", END)
builder.add_edge("subtract_node2", END)

# Compile
app = builder.compile()

# ------------------------
# 7. Print Graph (Mermaid text)
# ------------------------
print("\nGraph Structure (Mermaid):\n")
print(app.get_graph().draw_mermaid())

# ------------------------
# 8. Take user input
# ------------------------
n1 = int(input("\nEnter number1: "))
n2 = int(input("Enter number2: "))
op1 = input("Enter operation for first pair (+ or -): ")

n3 = int(input("Enter number3: "))
n4 = int(input("Enter number4: "))
op2 = input("Enter operation for second pair (+ or -): ")

# ------------------------
# 9. Run graph
# ------------------------
result = app.invoke({
    "number1": n1,
    "number2": n2,
    "operation": op1,
    "number3": n3,
    "number4": n4,
    "operation2": op2,
    "finalNumber": 0,
    "finalNumber2": 0
})

# ------------------------
# 10. Output
# ------------------------
print("\nResults:")
print("First Result:", result["finalNumber"])
print("Second Result:", result["finalNumber2"])
