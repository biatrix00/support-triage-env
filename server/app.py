"""
FastAPI server with explicit OpenEnv-compatible endpoints.
"""

from fastapi import FastAPI, Body
from pydantic import BaseModel
import uvicorn

from server.environment import TriageEnvironment
from models import TriageAction, TicketObservation, TriageState


class ResetRequest(BaseModel):
  task_id: str = "task_easy"


app = FastAPI(title="customer-support-triage")
env = TriageEnvironment()


@app.get("/health")
def health() -> dict:
  return {"status": "ok"}


@app.post("/reset", response_model=TicketObservation)
def reset(req: ResetRequest = Body(default=ResetRequest())) -> TicketObservation:
  return env.reset(task_id=req.task_id)


@app.post("/step", response_model=TicketObservation)
def step(action: TriageAction) -> TicketObservation:
  return env.step(action)


@app.get("/state", response_model=TriageState)
def state() -> TriageState:
  return env.state


def main() -> None:
  """Entrypoint expected by OpenEnv validation."""
  uvicorn.run("server.app:app", host="0.0.0.0", port=7860)


if __name__ == "__main__":
  main()
