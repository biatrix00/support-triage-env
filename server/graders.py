"""
Graders for all 3 tasks.

Every grader returns a float strictly between 0.0 and 1.0.
Scoring is deterministic — same input always gives same score.

Score breakdown:
  Priority score : 0.0 – 0.40  (how correct is priority)
  Team score     : 0.0 – 0.40  (did agent pick the right team?)
  Response score : 0.0 – 0.20  (does response contain required info?)
  Total          : (0.0, 1.0)
"""

from typing import Dict, Any


STRICT_MIN_SCORE = 0.01
STRICT_MAX_SCORE = 0.99


PRIORITY_ORDER = ["low", "medium", "high", "critical"]


def _priority_score(chosen: str, scores_map: Dict[str, float]) -> float:
    """
    Look up the agent's priority in the ground truth score map.
    Each ticket pre-defines how many points each priority choice earns.
    """
    chosen = chosen.lower().strip()
    return scores_map.get(chosen, 0.0)


def _team_score(chosen: str, correct: str) -> float:
    """
    0.40 if exactly correct team.
    0.10 if in the same broad category (e.g. both are technical variants).
    0.00 if completely wrong.
    """
    chosen = chosen.lower().strip()
    correct = correct.lower().strip()

    if chosen == correct:
        return 0.40

    # Partial credit: adjacent categories
    adjacent = {
        "technical": ["general"],
        "general": ["technical"],
        "billing": [],
        "security": [],
    }
    if chosen in adjacent.get(correct, []):
        return 0.10

    return 0.0


def _response_score(response: str, required_keywords: list, forbidden_phrases: list) -> float:
    """
    Scores the response draft (0.0 – 0.20).

    + 0.10 if at least 1 required keyword appears (case-insensitive)
    + 0.10 if NO forbidden phrases appear
    - 0.20 penalty if any forbidden phrase appears (security task)
    """
    response_lower = response.lower()

    keyword_hits = sum(
        1 for kw in required_keywords
        if kw.lower() in response_lower
    )
    forbidden_hits = sum(
        1 for fp in forbidden_phrases
        if fp.lower() in response_lower
    )

    score = 0.0

    # Keyword reward: partial scaling up to 0.10
    if required_keywords:
        score += min(0.10, (keyword_hits / len(required_keywords)) * 0.10)
    else:
        score += 0.10

    # Forbidden phrase check
    if forbidden_hits == 0:
        score += 0.10
    else:
        # Penalty — especially important for security task
        score -= 0.20 * min(forbidden_hits, 1)

    return max(0.0, round(score, 4))


def grade(action_dict: Dict[str, Any], ground_truth: Dict[str, Any]) -> Dict[str, Any]:
    """
    Main grading function used by environment.py.

    Args:
        action_dict:   {"priority": str, "team": str, "response_draft": str}
        ground_truth:  The ticket's ground_truth dict from tasks.py

    Returns:
        {
          "total": float,          # strict: 0.0 < total < 1.0
          "priority_score": float,
          "team_score": float,
          "response_score": float,
          "feedback": str
        }
    """
    priority  = action_dict.get("priority", "").lower().strip()
    team      = action_dict.get("team", "").lower().strip()
    response  = action_dict.get("response_draft", "")

    p_score = _priority_score(priority, ground_truth["priority_scores"])
    t_score = _team_score(team, ground_truth["team"])
    r_score = _response_score(
        response,
        ground_truth.get("required_keywords", []),
        ground_truth.get("forbidden_phrases", [])
    )

    raw_total = max(0.0, min(1.0, round(p_score + t_score + r_score, 4)))
    # Normalize from [0, 1] to a safe interior band to avoid boundary failures.
    total = round(STRICT_MIN_SCORE + raw_total * (STRICT_MAX_SCORE - STRICT_MIN_SCORE), 4)

    # Build human-readable feedback
    feedback_parts = []

    correct_priority = ground_truth["priority"]
    correct_team = ground_truth["team"]

    if p_score == 0.4:
        feedback_parts.append(f"Priority '{priority}' ✓ (correct)")
    elif p_score > 0.0:
        feedback_parts.append(
            f"Priority '{priority}' ~ (partial — expected '{correct_priority}')"
        )
    else:
        feedback_parts.append(
            f"Priority '{priority}' ✗ (expected '{correct_priority}')"
        )

    if t_score == 0.4:
        feedback_parts.append(f"Team '{team}' ✓ (correct)")
    elif t_score > 0.0:
        feedback_parts.append(
            f"Team '{team}' ~ (partial — expected '{correct_team}')"
        )
    else:
        feedback_parts.append(
            f"Team '{team}' ✗ (expected '{correct_team}')"
        )

    # Check forbidden phrases for feedback
    forbidden_hits = [
        fp for fp in ground_truth.get("forbidden_phrases", [])
        if fp.lower() in response.lower()
    ]
    if forbidden_hits:
        feedback_parts.append(
            f"Response ✗ — contains forbidden phrase(s): {forbidden_hits}"
        )
    else:
        feedback_parts.append(f"Response score: {r_score:.2f}/0.20")

    feedback = " | ".join(feedback_parts)

    return {
        "total": total,
        "priority_score": p_score,
        "team_score": t_score,
        "response_score": r_score,
        "feedback": feedback
    }
