from typing import Optional
from pydantic import BaseModel


class TriageAction(BaseModel):
    """What the agent decides for each ticket."""
    priority: str        # "low" | "medium" | "high" | "critical"
    team: str            # "billing" | "technical" | "security" | "general"
    response_draft: str  # Opening reply message to the customer


class TicketObservation(BaseModel):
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


class TriageState(BaseModel):
    """Internal state of the environment."""
    episode_id: Optional[str] = None
    step_count: int = 0
    task_id: str = ""
    current_ticket_id: str = ""
