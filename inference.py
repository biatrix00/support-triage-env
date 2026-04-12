"""
inference.py — Baseline inference script for Customer Support Triage Environment.

Uses OpenAI-compatible client pointed at competition API endpoint.
Runs all 3 tasks and emits [START] / [STEP] / [END] structured logs.

Required environment variables:
  API_BASE_URL  — LLM API endpoint (provided by competition)
  MODEL_NAME    — Model identifier  (provided by competition)
  HF_TOKEN      — Hugging Face token / API key
  ENV_URL       — Running environment URL (default: http://localhost:7860)
"""

import os
import json
import urllib.error
import urllib.request

# ── Configuration ──────────────────────────────────────────────────────────────
# Defaults are set as per hackathon requirements
API_BASE_URL = os.environ.get("API_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME   = os.environ.get("MODEL_NAME", "gpt-4o-mini")
HF_TOKEN     = os.environ.get("HF_TOKEN") or os.environ.get("API_KEY")  # REQUIRED
ENV_URL      = os.environ.get("ENV_URL", "http://localhost:7860")

# Validate required environment variables
if not HF_TOKEN:
    raise ValueError(
        "HF_TOKEN environment variable is required. "
        "Set it before running inference.py"
    )

TASKS        = ["task_easy", "task_medium", "task_hard"]
EPISODES_PER_TASK = 3   # Run 3 episodes per task and average the score

# ── LLM Client ─────────────────────────────────────────────────────────────────

def call_chat_completion(messages: list[dict], max_tokens: int = 300, temperature: float = 0.1) -> str:
    """Call an OpenAI-compatible chat completions endpoint without external SDK deps."""
    endpoint = f"{API_BASE_URL.rstrip('/')}/chat/completions"
    payload = json.dumps(
        {
            "model": MODEL_NAME,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": messages,
        }
    ).encode("utf-8")

    request = urllib.request.Request(
        endpoint,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {HF_TOKEN}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            raw_body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"LLM API returned HTTP {exc.code}: {error_body[:300]}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"LLM API request failed: {exc.reason}") from exc

    try:
        response_data = json.loads(raw_body)
        return response_data["choices"][0]["message"]["content"]
    except (json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
        raise RuntimeError(f"Invalid LLM API response format: {raw_body[:300]}") from exc


def post_env(path: str, payload: dict) -> dict:
    """Call environment HTTP endpoints directly (no openenv client dependency)."""
    endpoint = f"{ENV_URL.rstrip('/')}{path}"
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw_body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"ENV API {path} HTTP {exc.code}: {error_body[:300]}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"ENV API {path} request failed: {exc.reason}") from exc

    try:
        return json.loads(raw_body)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Invalid ENV API response from {path}: {raw_body[:300]}") from exc


# ── Agent prompt builder ────────────────────────────────────────────────────────

def build_prompt(observation: dict) -> str:
    return f"""You are a customer support triage agent. Analyze the following support ticket and make a triage decision.

TICKET ID: {observation['ticket_id']}
SUBJECT: {observation['subject']}
CUSTOMER TIER: {observation['customer_tier']}
PREVIOUS CONTACTS: {observation['previous_tickets']}

MESSAGE:
{observation['body']}

Your task:
1. Assign a PRIORITY: one of [low, medium, high, critical]
2. Route to the correct TEAM: one of [billing, technical, security, general]
3. Write a SHORT RESPONSE DRAFT to send to the customer (2-3 sentences max)

Rules:
- "critical" priority = production down, data breach, all users affected, enterprise outage
- "high" priority = significant impact, paying customer issue, revenue affected
- "medium" priority = important but not urgent, single user affected
- "low" priority = minor request, cosmetic issue, general question
- If ticket mentions seeing OTHER users' data → route to "security" team
- If ticket mentions unauthorized access or login from unknown location → route to "security" team
- For security issues, your response MUST NOT mention "data breach", "security incident", or "vulnerability"

Respond ONLY with a valid JSON object, no other text:
{{
  "priority": "critical",
  "team": "technical",
  "response_draft": "Thank you for contacting us. We have escalated this to our technical team as a priority..."
}}"""


# ── Agent decision ──────────────────────────────────────────────────────────────

def get_agent_action(observation: dict) -> dict:
    """Call the LLM and parse its triage decision."""
    prompt = build_prompt(observation)

    raw = call_chat_completion(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert customer support triage agent. "
                    "Always respond with valid JSON only."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ]
    ).strip()

    # Strip markdown code fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()

    action = json.loads(raw)

    # Validate required fields
    assert "priority" in action, "Missing 'priority' in response"
    assert "team" in action, "Missing 'team' in response"
    assert "response_draft" in action, "Missing 'response_draft' in response"

    # Normalize
    action["priority"] = action["priority"].lower().strip()
    action["team"]     = action["team"].lower().strip()

    return action


# ── Main inference loop ─────────────────────────────────────────────────────────

def run_task(task_id: str) -> dict:
    """Run one task for EPISODES_PER_TASK episodes and return aggregated results."""

    episode_scores = []

    for episode_num in range(1, EPISODES_PER_TASK + 1):
        print(f"[START] task={task_id} env=customer-support-triage model={MODEL_NAME} episode={episode_num}", flush=True)
        try:
            # 1. Reset environment
            obs = post_env("/reset", {"task_id": task_id})

            # 2. Get agent decision
            obs_dict = {
                "ticket_id": obs["ticket_id"],
                "subject": obs["subject"],
                "body": obs["body"],
                "customer_tier": obs["customer_tier"],
                "previous_tickets": obs["previous_tickets"],
                "task_id": obs["task_id"],
            }
            action_dict = get_agent_action(obs_dict)

            # 3. Submit action
            step_result = post_env(
                "/step",
                {
                    "priority": action_dict["priority"],
                    "team": action_dict["team"],
                    "response_draft": action_dict["response_draft"],
                },
            )
            reward = float(step_result.get("reward", 0.0))
            reward = min(0.999, max(0.001, reward))
            done = bool(step_result.get("done", True))

            action_str = (
                f"priority={action_dict['priority']} "
                f"team={action_dict['team']} "
                f"response={action_dict['response_draft'][:50]}..."
            )
            print(
                f"[STEP] step=1 action='{action_str}' reward={reward:.3f} done={'true' if done else 'false'} error=null",
                flush=True
            )
            episode_scores.append(reward)
        except Exception as e:
            error_msg = str(e).replace('\n', ' ')[:100]
            fallback_reward = 0.001
            print(
                f"[STEP] step=1 action='error' reward={fallback_reward:.3f} done=true error='{error_msg}'",
                flush=True
            )
            episode_scores.append(fallback_reward)

    avg_score = round(sum(episode_scores) / len(episode_scores), 3)
    # Competition validator requires each task score to be strictly between 0 and 1.
    avg_score = min(0.999, max(0.001, avg_score))
    rewards_str = ",".join(f"{s:.3f}" for s in episode_scores)

    # [END] format: success=<true|false> steps=<n> score=<score> rewards=<r1,r2,...>
    success = avg_score >= 0.5  # Consider success if average score >= 0.5
    print(
        f"[END] success={'true' if success else 'false'} steps={EPISODES_PER_TASK} score={avg_score:.3f} rewards={rewards_str}",
        flush=True
    )

    return {"task_id": task_id, "avg_score": avg_score, "episode_scores": episode_scores}


def main():
    # Single [START] for overall inference run
    print(f"[START] task=all_tasks env=customer-support-triage model={MODEL_NAME}", flush=True)

    all_results = []
    for task_id in TASKS:
        result = run_task(task_id)
        all_results.append(result)

    overall_avg = round(
        sum(r["avg_score"] for r in all_results) / len(all_results), 3
    )

    # Overall summary
    print(f"\n=== OVERALL RESULTS ===", flush=True)
    for r in all_results:
        print(f"  {r['task_id']}: {r['avg_score']:.3f}", flush=True)
    print(f"  Overall Average: {overall_avg:.3f}", flush=True)


if __name__ == "__main__":
    main()
