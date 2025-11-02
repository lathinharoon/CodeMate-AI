from langchain.agents import create_agent
from langchain.tools import tool

documenter_agent = create_agent(model='mistral-medium', tools=[], system_prompt="Generate docstrings and markdown documentation for the provided code.",)

@tool("documentation_tool", description="Generate docstrings and markdown documentation.")
def call_documentation(code: str, review_feedback: str) -> str:
    # build prompt combining code + feedback
    combined = f"Code:\n{code}\n\nFeedback:\n{review_feedback}"
    result = documenter_agent.invoke({"messages": [{"role": "user", "content": combined}]})
    return result["messages"][-1].text
