# agents/langgraph_pipeline.py

from langgraph.graph import StateGraph, END
from agents.langchain_agents import (
    research_tool,
    outline_tool,
    writer_tool,
    editor_tool,
    seo_tool
)
from typing import TypedDict

# Define state type
class AgentState(TypedDict):
    topic: str
    tone: str
    context: str
    outline: str
    draft: str
    final: str
    keywords: str

# 🧠 Node: Research
def research_node(state: AgentState) -> AgentState:
    # Explicitly mapping arguments for safer tool execution
    context = research_tool.invoke({"topic": state["topic"]})
    return {**state, "context": context}

# 🧠 Node: Outline
def outline_node(state: AgentState) -> AgentState:
    outline = outline_tool.invoke({
        "topic": state["topic"],
        "context": state["context"]
    })
    return {**state, "outline": outline}

# 🧠 Node: Writer
def writer_node(state: AgentState) -> AgentState:
    draft = writer_tool.invoke({
        "topic": state["topic"],
        "outline": state["outline"]
    })
    return {**state, "draft": draft}

# 🧠 Node: Editor (with tone)
def editor_node(state: AgentState) -> AgentState:
    final = editor_tool.invoke({
        "draft": state["draft"],
        "tone": state.get("tone", "Professional")
    })
    return {**state, "final": final}

# 🧠 Node: SEO
def seo_node(state: AgentState) -> AgentState:
    # Mapping state['final'] to the tool's 'content' argument
    keywords = seo_tool.invoke({"content": state["final"]})
    return {**state, "keywords": keywords}

# 🧠 Build Graph
builder = StateGraph(AgentState)

# Add Nodes
builder.add_node("research_node", research_node)
builder.add_node("outline_node", outline_node)
builder.add_node("writer_node", writer_node)
builder.add_node("editor_node", editor_node)
builder.add_node("seo_node", seo_node)

# Set Edges
builder.set_entry_point("research_node")
builder.add_edge("research_node", "outline_node")
builder.add_edge("outline_node", "writer_node")
builder.add_edge("writer_node", "editor_node")
builder.add_edge("editor_node", "seo_node")
builder.add_edge("seo_node", END)  # Corrected from set_finish_point to END

# Export graph
graph = builder.compile()