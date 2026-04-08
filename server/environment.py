"""
Core environment logic.
Implements the 3 required methods: reset(), step(), state.

This is what the FastAPI server wraps and exposes as HTTP endpoints.
"""

import random
import uuid

from openenv.core.env_server import Environment

# These imports resolve relative to the server/ directory
try:
    from models import TriageAction, TicketObservation, TriageState
    from server.tasks import TASKS
    from server.graders import grade
except ImportError:
    from ..models import TriageAction, TicketObservation, TriageState
    from tasks import TASKS
    from graders import grade


class TriageEnvironment(Environment):
    """
    Customer Support Ticket Triage Environment.

    Each episode:
      1. reset(task_id) → picks a random ticket from the requested task
      2. step(action)   → grades the triage decision, returns reward + done=True
      3. state          → returns current episode metadata

    One ticket = one episode. done=True after a single step.
    """

    def __init__(self):
        self._state = TriageState()
        self._current_ticket = None
        self._current_ground_truth = None
        self._task_id = "task_easy"

    def reset(self, task_id: str = None) -> TicketObservation:
        """
        Start a new episode.
        Picks a random ticket from the requested task pool.
        """
        # Default to easy if no task specified
        if task_id is None:
            task_id = "task_easy"

        if task_id not in TASKS:
            raise ValueError(
                f"Unknown task_id '{task_id}'. "
                f"Valid options: {list(TASKS.keys())}"
            )

        self._task_id = task_id
        ticket_pool = TASKS[task_id]["tickets"]
        ticket_data = random.choice(ticket_pool)

        self._current_ticket = ticket_data
        self._current_ground_truth = ticket_data["ground_truth"]

        self._state = TriageState(
            episode_id=str(uuid.uuid4()),
            step_count=0,
            task_id=task_id,
            current_ticket_id=ticket_data["ticket_id"]
        )

        return TicketObservation(
            done=False,
            reward=None,
            ticket_id=ticket_data["ticket_id"],
            subject=ticket_data["subject"],
            body=ticket_data["body"],
            customer_tier=ticket_data["customer_tier"],
            previous_tickets=ticket_data["previous_tickets"],
            task_id=task_id,
            feedback=""
        )

    def step(self, action: TriageAction) -> TicketObservation:
        """
        Agent submits a triage decision.
        Grader scores it and returns reward + done=True.
        """
        if self._current_ticket is None:
            raise RuntimeError("Call reset() before step().")

        self._state.step_count += 1

        action_dict = {
            "priority": action.priority,
            "team": action.team,
            "response_draft": action.response_draft
        }

        result = grade(action_dict, self._current_ground_truth)

        return TicketObservation(
            done=True,
            reward=result["total"],
            ticket_id=self._current_ticket["ticket_id"],
            subject=self._current_ticket["subject"],
            body=self._current_ticket["body"],
            customer_tier=self._current_ticket["customer_tier"],
            previous_tickets=self._current_ticket["previous_tickets"],
            task_id=self._task_id,
            feedback=result["feedback"]
        )

    @property
    def state(self) -> TriageState:
        return self._state
