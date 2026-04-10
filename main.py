"""Simple agent server for Kuhn Poker.

This is a simplified version of badm-ai/agent-runtime.
It's designed for quick deployment with minimal configuration.
"""

import time
import tracemalloc
from typing import Dict, Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from agent import choose_action


app = FastAPI(
    title="Kuhn Poker Agent",
    description="Template agent for BADM tournaments",
    version="1.0.0"
)


class AgentRequest(BaseModel):
    """Request for agent action."""
    observation: Dict[str, Any]
    game_id: str
    match_id: str


class AgentResponse(BaseModel):
    """Agent's action with metrics."""
    action: str
    metrics: Dict[str, float]


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/agent", response_model=AgentResponse)
def get_agent_action(request: AgentRequest) -> AgentResponse:
    """Get agent's action for given observation."""
    observation = request.observation
    legal_actions = observation.get("legal_actions", [])

    if not legal_actions:
        raise HTTPException(400, "No legal actions available")

    # Track metrics
    tracemalloc.start()
    start_time = time.perf_counter()

    try:
        # Get action from agent
        action = choose_action(observation)

        # Measure metrics
        end_time = time.perf_counter()
        _, peak_memory = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        # Validate action
        if action not in legal_actions:
            raise HTTPException(400, f"Illegal action: {action}")

        return AgentResponse(
            action=action,
            metrics={
                "time_ms": round((end_time - start_time) * 1000, 2),
                "memory_mb": round(peak_memory / (1024 * 1024), 4),
            }
        )

    except Exception as e:
        tracemalloc.stop()
        raise HTTPException(500, f"Agent error: {str(e)}")


@app.get("/")
def root():
    """Root endpoint."""
    return {
        "name": "Kuhn Poker Agent Template",
        "game": "kuhn_poker",
        "endpoints": {
            "health": "/health",
            "agent": "/agent (POST)"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
