from typing import TypedDict, List
from langgraph.graph import StateGraph

# 1. Define state
class State(TypedDict):
    name: str
    age: int
    skills: List[str]
    result: str

# 2. Node 1: Greeting
def greet_node(state: State) -> State:
    message = f"{state['name']}, welcome to the system! "
    
    return {
        **state,
        "result": state.get("result", "") + message
    }

# 3. Node 2: Age description
def age_node(state: State) -> State:
    message = f"You are {state['age']} years old! "
    
    return {
        **state,
        "result": state.get("result", "") + message
    }

# 4. Node 3: Skills formatting
def skills_node(state: State) -> State:
    skills_str = ", ".join(state["skills"])
    message = f"You have skills in: {skills_str}"
    
    return {
        **state,
        "result": state.get("result", "") + message
    }

# 5. Build graph
builder = StateGraph(State)

builder.add_node("greet", greet_node)
builder.add_node("age", age_node)
builder.add_node("skills", skills_node)

# Flow (VERY IMPORTANT)
builder.set_entry_point("greet")
builder.add_edge("greet", "age")
builder.add_edge("age", "skills")
builder.set_finish_point("skills")

graph = builder.compile()

# 6. Take user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))
skills_input = input("Enter your skills (comma separated): ")
skills = [s.strip() for s in skills_input.split(",")]

# 7. Run graph
result = graph.invoke({
    "name": name,
    "age": age,
    "skills": skills,
    "result": ""
})

# 8. Output
print(result["result"])
