from dataclasses import dataclass
from typing import Optional
from openenv.core.env_server import Action, Observation, State


@dataclass
class TriageAction(Action):
    """What the agent decides for each ticket."""
    priority: str        # "low" | "medium" | "high" | "critical"
    team: str            # "billing" | "technical" | "security" | "general"
    response_draft: str  # Opening reply message to the customer


@dataclass
class TicketObservation(Observation):
    """What the agent sees — the ticket + feedback after each step."""
    done: bool
    reward: Optional[float]
    ticket_id: str
    subject: str
    body: str
    customer_tier: str       # "free" | "pro" | "enterprise"
    previous_tickets: int    # How many times this customer contacted before
    task_id: str             # Which task this ticket belongs to
    feedback: str            # Human-readable feedback after step (empty before step)


@dataclass
class TriageState(State):
    """Internal state of the environment."""
    episode_id: Optional[str] = None
    step_count: int = 0
    task_id: str = ""
    current_ticket_id: str = ""
