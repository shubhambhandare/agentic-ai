from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
import random

# ------------------------
# 1. Define State
# ------------------------
class GameState(TypedDict):
    player_name: str
    target: int
    guesses: List[int]
    attempts: int
    lower_bound: int
    upper_bound: int
    hint: str

# ------------------------
# 2. Setup Node
# ------------------------
def setup(state: GameState) -> GameState:
    print("\nGame started!")
    state["target"] = random.randint(1, 20)
    return state

# ------------------------
# 3. Guess Node
# ------------------------
def guess_node(state: GameState) -> GameState:
    guess = (state["lower_bound"] + state["upper_bound"]) // 2
    print(f"AI guesses: {guess}")

    state["guesses"].append(guess)
    state["attempts"] += 1
    return state

# ------------------------
# 4. Hint Node
# ------------------------
def hint_node(state: GameState) -> GameState:
    last_guess = state["guesses"][-1]
    target = state["target"]

    if last_guess == target:
        state["hint"] = "correct"
        print("✅ Correct guess!")
    elif last_guess < target:
        state["hint"] = "higher"
        print("Hint: Higher ⬆️")
        state["lower_bound"] = last_guess + 1
    else:
        state["hint"] = "lower"
        print("Hint: Lower ⬇️")
        state["upper_bound"] = last_guess - 1

    return state

# ------------------------
# 5. Router (Loop Logic)
# ------------------------
def should_continue(state: GameState) -> str:
    if state["hint"] == "correct":
        return "end"
    elif state["attempts"] >= 7:
        return "end"
    else:
        return "continue"

# ------------------------
# 6. Build Graph
# ------------------------
builder = StateGraph(GameState)

# Nodes
builder.add_node("setup", setup)
builder.add_node("guess", guess_node)
builder.add_node("hint", hint_node)
builder.add_node("router", lambda state: state)  # pass-through

# Flow
builder.add_edge(START, "setup")
builder.add_edge("setup", "guess")
builder.add_edge("guess", "hint")
builder.add_edge("hint", "router")

# Conditional loop
builder.add_conditional_edges(
    "router",
    should_continue,
    {
        "continue": "guess",
        "end": END
    }
)

# Compile
app = builder.compile()

# ------------------------
# 7. Print Graph
# ------------------------
print("\nGraph Structure:\n")
print(app.get_graph().draw_mermaid())

# ------------------------
# 8. Run Game
# ------------------------
state = {
    "player_name": "Student",
    "target": 0,  # will be set in setup
    "guesses": [],
    "attempts": 0,
    "lower_bound": 1,
    "upper_bound": 20,
    "hint": ""
}

result = app.invoke(state)

# ------------------------
# 9. Final Output
# ------------------------
print("\nGame Over")
print("Target was:", result["target"])
print("Guesses:", result["guesses"])
print("Attempts:", result["attempts"])
