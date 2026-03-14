# FINAL SUMMARIZER

from src.langgraphagenticai.state.state import AgentState
from src.langgraphagenticai.LLMs.llm import llm

def summarizer_agent(state: AgentState):
    question = state["question"]
    research = state["research_data"]
    prompt = f"""
    Question:{question}
    Research Data : {research}
    Provide a detailed but clear research answer.
    Highlight important things in bullet points.
    
    """
    response = llm.invoke(prompt)
    return {"final summary" : response.content}