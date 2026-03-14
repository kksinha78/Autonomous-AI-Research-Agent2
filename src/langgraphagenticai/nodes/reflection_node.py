# REFLECTION AGENT

from src.langgraphagenticai.state.state import AgentState
from src.langgraphagenticai.LLMs.llm import llm

def reflection_agent(state: AgentState):
    question = state["question"]
    research = state["research_data"]
    prompt = f"""
    Question = {question}
    
    Research Data = {research}
    
    If this research is sufficient to answer the question?
    
    Reply only:
    Yes
    or 
    No
    """
    response = llm.invoke(prompt)
    return {"reflection":response.content}

