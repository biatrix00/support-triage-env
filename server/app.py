"""
FastAPI server — one line of meaningful code.
create_fastapi_app() auto-generates all endpoints:
  GET  /health
  POST /reset
  POST /step
  GET  /state
  GET  /docs  (Swagger UI)
"""

from openenv.core.env_server import create_fastapi_app
from server.environment import TriageEnvironment
from models import TriageAction, TicketObservation

app = create_fastapi_app(
    TriageEnvironment, 
    TriageAction, 
    TicketObservation,
    stateful=True  # Maintain environment state between requests
)
