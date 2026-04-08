"""
WebSocket client for the Triage environment.
This is what external code (like inference.py) uses to talk to the server.
Maintains a persistent WebSocket connection for efficient multi-step interactions.
"""

from typing import Dict
from openenv.core import EnvClient
from openenv.core.client_types import StepResult
from openenv.core.env_server.types import State
from models import TriageAction, TicketObservation, TriageState


class TriageEnvClient(EnvClient[TriageAction, TicketObservation, State]):

    def _step_payload(self, action: TriageAction) -> Dict:
        """Convert TriageAction to JSON payload for step message."""
        return {
            "priority": action.priority,
            "team": action.team,
            "response_draft": action.response_draft,
        }

    def _parse_result(self, payload: Dict) -> StepResult[TicketObservation]:
        """Parse server response into StepResult[TicketObservation]."""
        obs_data = payload.get("observation", payload)
        observation = TicketObservation(
            done=obs_data.get("done", False),
            reward=obs_data.get("reward"),
            ticket_id=obs_data.get("ticket_id", ""),
            subject=obs_data.get("subject", ""),
            body=obs_data.get("body", ""),
            customer_tier=obs_data.get("customer_tier", "free"),
            previous_tickets=obs_data.get("previous_tickets", 0),
            task_id=obs_data.get("task_id", ""),
            feedback=obs_data.get("feedback", ""),
        )
        
        return StepResult(
            observation=observation,
            reward=payload.get("reward"),
            done=payload.get("done", False),
        )

    def _parse_state(self, payload: Dict) -> State:
        """Parse server response into State object."""
        return State(
            episode_id=payload.get("episode_id"),
            step_count=payload.get("step_count", 0),
        )
