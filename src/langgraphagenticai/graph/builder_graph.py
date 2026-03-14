# BUILD GRAP
from langgraph.graph import StateGraph, END
from IPython.display import Image, display
from src.langgraphagenticai.state.state import AgentState
from src.langgraphagenticai.nodes.planner_node import planner_agent
from src.langgraphagenticai.nodes.reflection_node import reflection_agent
from src.langgraphagenticai.nodes.research_node import research_agent
from src.langgraphagenticai.nodes.tool_router_node import tool_router_agent
from src.langgraphagenticai.nodes.summarizer_node import summarizer_agent
from src.langgraphagenticai.nodes.reflection_router_node import reflection_router

def build_graph():
    builder = StateGraph(AgentState)

    #add nodes

    builder.add_node("planner",planner_agent)
    builder.add_node("tool_router",tool_router_agent)
    builder.add_node("research",research_agent)

    builder.add_node("reflect",reflection_agent)
    builder.add_node("summarize",summarizer_agent)

    #builder.add_node("reflection_router",reflection_router)

    #creating graph
    builder.set_entry_point("planner")
    builder.add_edge("planner","tool_router")
    builder.add_edge("tool_router","research")
    builder.add_edge("research","reflect")
    builder.add_conditional_edges("reflect",
                                reflection_router,
                                {"summarize":"summarize",
                                "tool_router":"tool_router"
                                }
                                )
                                
                                
    builder.add_edge("summarize", END)
    return builder.compile()
    # display(Image(graph.get_graph().draw_mermaid_png()))
