import streamlit as st
from src.langgraphagenticai.graph.builder_graph import build_graph

# Load LangGraph agent
graph = build_graph()

st.set_page_config(page_title="Autonomous Research Agent")
st.title("🔎 Autonomous AI Research Agent")
st.write("Ask any research question")
# question = st.text_input("Enter your question")

user_input = st.chat_input("Ask a question")
if user_input:
    with st.spinner("Researching..."):
        result = graph.invoke({"question": user_input})
    st.chat_message("user").write(user_input)
    st.chat_message("assistant").write(result["research_data"])
