from langchain.agents import create_agent
from langchain.tools import tool

tester_agent = create_agent(model='mistral-medium', tools=[], system_prompt="Generate pytest unit tests for the provided code.",)

@tool("test_generator_tool", description="Generate pytest unit tests.")
def call_test_generator(code: str, documentation: str) -> str:
    combined = f"Code:\n{code}\n\nDocumentation:\n{documentation}"
    result = tester_agent.invoke({"messages": [{"role": "user", "content": combined}]})
    return result["messages"][-1].text
