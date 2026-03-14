

from src.langgraphagenticai.state.state import AgentState
from src.langgraphagenticai.LLMs.llm import llm


# PLANNER AGENT
def planner_agent(state:AgentState):
    question = state["question"]
    prompt = f"""
    you are a reasearch planner.
    Create a short research plan for question.
    {question}
    """
    response = llm.invoke(prompt)
    return {"plan":response.content}
    