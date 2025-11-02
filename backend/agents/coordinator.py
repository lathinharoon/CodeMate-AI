from langchain.agents import create_agent
from langchain.tools import tool
from backend.agents.documenter import call_documentation
from backend.agents.reviewer import call_code_review
from backend.agents.tester import call_test_generator

@tool("run_pipeline", description="Run review → documentation → tests pipeline.")
def run_pipeline(code: str) -> dict:
    # call_code_review, call_documentation, and call_test_generator are Tool objects
    # returned by the @tool decorator, so use their .run(...) method.
    review = call_code_review.run(code)
    doc = call_documentation.run(code, review)
    tests = call_test_generator.run(code, doc)
    return {"review": review, "documentation": doc, "tests": tests}

coordinator_agent = create_agent(
    model='mistral-large',
    tools=[call_code_review, call_documentation, call_test_generator, run_pipeline],
    system_prompt="Agent that coordinates code review, documentation, and testing.",
)

def call_coordinator(code: str) -> dict:
    response = coordinator_agent.invoke({"messages":[{"role":"user","content":code}]})
    return response["messages"][-1].text