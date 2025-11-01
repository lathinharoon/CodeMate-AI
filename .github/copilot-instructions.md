# CodeMate AI Development Guide

## Project Overview
CodeMate AI is a multi-agent system for automating developer tasks using LLMs. The system consists of specialized agents for code review, documentation generation, and test creation, orchestrated by a coordinator agent.

## Architecture & Data Flow
- Backend: FastAPI-based REST API (`backend/main.py`)
- Agent System: Individual agents in `backend/agents/` coordinate through the `coordinator.py` agent
- Data Persistence: Supports both SQLite and Supabase (`backend/db/models.py`)
- API Routes: Versioned endpoints in `backend/routes/v1.py`

## Key Development Patterns

### Agent Implementation
Each agent should:
1. Be implemented as an independent module in `backend/agents/`
2. Have clear input/output contracts for coordinator integration
3. Use async/await for FastAPI compatibility
Example: See route structure in `backend/routes/v1.py`

### API Endpoints
- All endpoints accept POST requests with `code: str` parameter
- Response format matches the example in README.md:
```json
{
  "review": ["feedback1", "feedback2"],
  "documentation": "formatted_docs",
  "tests": ["test1", "test2"]
}
```

### Development Environment
```bash
# Setup virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run development server
./run.sh
```

## Integration Points
1. MistralAI API via LangChain - Used by all agents for processing
2. SQLite/Supabase - Configurable via environment variables
3. FastAPI endpoints - Entry points for external tools/CI integration

## Testing & Development
- API testing can be done via Postman or curl
- Agent development should start with the `/review` endpoint
- Pipeline testing uses the `/pipeline` endpoint for full workflow

## Common Tasks
1. Adding a new agent:
   - Create module in `backend/agents/`
   - Update `coordinator.py` orchestration logic
   - Add corresponding endpoint in `routes/v1.py`

2. Extending the pipeline:
   - Modify `coordinator.py` to include new agent
   - Update response schema in `routes/v1.py`

## Project-Specific Conventions
- All agents use async/await for consistency
- HTTP responses follow the pattern: `{"agent_name": response_data}`
- Agent modules should implement a common interface (TBD in `coordinator.py`)