"""
HTTP client for the Triage environment.
This is what external code (like inference.py) uses to talk to the server.
"""

from openenv.core.http_env_client import HTTPEnvClient
from openenv.core.types import StepResult
from models import TriageAction, TicketObservation, TriageState


class TriageEnvClient(HTTPEnvClient[TriageAction, TicketObservation]):

    def _step_payload(self, action: TriageAction) -> dict:
        return {
            "priority": action.priority,
            "team": action.team,
            "response_draft": action.response_draft,
        }

    def _parse_result(self, payload: dict) -> StepResult:
        return StepResult(
            observation=TicketObservation(
                done=payload["done"],
                reward=payload.get("reward"),
                ticket_id=payload["ticket_id"],
                subject=payload["subject"],
                body=payload["body"],
                customer_tier=payload["customer_tier"],
                previous_tickets=payload["previous_tickets"],
                task_id=payload["task_id"],
                feedback=payload.get("feedback", ""),
            ),
            reward=payload.get("reward", 0.0),
            done=payload["done"],
        )

    def _parse_state(self, payload: dict) -> TriageState:
        return TriageState(
            episode_id=payload.get("episode_id"),
            step_count=payload.get("step_count", 0),
            task_id=payload.get("task_id", ""),
            current_ticket_id=payload.get("current_ticket_id", ""),
        )
