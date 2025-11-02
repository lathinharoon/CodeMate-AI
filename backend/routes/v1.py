from fastapi import APIRouter

from backend.agents.coordinator import call_coordinator
from backend.agents.documenter import call_documentation
from backend.agents.reviewer import call_code_review
from backend.agents.tester import call_test_generator


router = APIRouter(prefix="/v1")

@router.get("/status")
async def get_status():
    return {"status": "API is running"}

@router.post("/review")
async def review_code(code: str):
    return call_code_review.run(code)

@router.post("/document")
async def document_code(code: str):
    return call_documentation.run(code)

@router.post("/test")
async def test_code(code: str):
    return call_test_generator.run(code)

@router.post("/pipeline")
async def run_pipeline(code: str):
    return run_pipeline(code)

@router.post("/agentic")
async def agentic_process(code: str):
    return call_coordinator(code)

@router.get("/logs")
async def get_logs():
    # Placeholder for retrieving logs
    return {"logs": "Log data here"}