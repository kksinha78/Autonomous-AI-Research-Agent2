# tool router agent

from src.langgraphagenticai.state.state import AgentState
from src.langgraphagenticai.LLMs.llm import llm

def tool_router_agent(state: AgentState):
    question = state["question"]
    prompt = f"""
    Decide the best tool to research this question.
    {question}
    
    Tools available :
    1.duckduck
    2.tavily
    3.wiki
    4.arxiv
    Return only the tool name
    """
    response = llm.invoke(prompt)
    tool_choice = response.content.strip().lower()
    return {"tool_choice":tool_choice}
    # return {"tool":tool_choice}
    