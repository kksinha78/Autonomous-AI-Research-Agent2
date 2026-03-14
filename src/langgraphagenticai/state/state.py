
from typing import TypedDict
class AgentState(TypedDict):
    question: str
    plan: str
    tool_choice: str
    research_data: str
    reflection: str
    final_answer: str