# REFLECTION DECISION

from src.langgraphagenticai.state.state import AgentState

def reflection_router(state:AgentState):
    if "YES" in state["reflection"].upper():
        return "summarize"
    else:
        return "tool_router"
        