from langchain.agents import create_agent
from langchain.tools import tool

reviewer_agent = create_agent("mistral-medium", tools=[], system_prompt="Review the following python code for bugs, style, and type hints." )

@tool("code_review_tool", description="Review python code for bugs, style, type hints.")
def call_code_review(code: str) -> str:
    response = reviewer_agent.invoke({"messages":[{"role":"user","content":code}]})
    return response["message"][-1].text
