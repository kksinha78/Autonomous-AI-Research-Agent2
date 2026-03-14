# Research agent
from src.langgraphagenticai.state.state import AgentState
from src.langgraphagenticai.tools.duckduck_tool import duckduck
from src.langgraphagenticai.tools.tavily_tool import tavily
from src.langgraphagenticai.tools.arxiv_tool import arxiv
from src.langgraphagenticai.tools.wiki import wiki



def research_agent(state: AgentState):
    tool = state["tool_choice"]
    question = state["question"]
    if tool == 'duckduck':
        result = duckduck.run(question)
    elif tool == 'tavily':
        result = tavily.run(question)
    elif tool == 'wiki':
        result = wiki.run(question)
    else:
        result = arxiv.run(question)
    return {"research_data": result}