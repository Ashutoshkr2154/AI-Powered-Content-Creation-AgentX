# agents/langchain_pipeline.py

from agents.langchain_agents import (
    research_tool,
    outline_tool,
    writer_tool,
    editor_tool,
    seo_tool
)
from langchain_core.runnables import RunnableLambda

# Step 1: Research
# We use {**x, ...} to preserve the original input (like 'tone') for later steps
research_chain = RunnableLambda(lambda x: {
    **x,
    "context": research_tool.invoke(x["topic"])
})

# Step 2: Outline
outline_chain = RunnableLambda(lambda x: {
    **x,
    "outline": outline_tool.invoke({
        "topic": x["topic"],
        "context": x["context"]
    })
})

# Step 3: Write Draft
write_chain = RunnableLambda(lambda x: {
    **x,
    "draft": writer_tool.invoke({
        "topic": x["topic"],
        "outline": x["outline"]
    })
})

# Step 4: Edit with Tone
# Now 'tone' is available in 'x' because we preserved it in previous steps
edit_chain = RunnableLambda(lambda x: {
    **x,
    "final": editor_tool.invoke({
        "draft": x["draft"],
        "tone": x.get("tone", "Professional")
    })
})

# Step 5: SEO Keywords Extraction
seo_chain = RunnableLambda(lambda x: {
    "content": x["final"],
    "keywords": seo_tool.invoke(x["final"])
})

# Combine the chain
chain = research_chain | outline_chain | write_chain | edit_chain | seo_chain