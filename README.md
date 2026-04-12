---
title: Customer Support Triage
emoji: 🎫
colorFrom: blue
colorTo: purple
sdk: docker
pinned: false
---

# Customer Support Ticket Triage Environment

An OpenEnv-compatible RL environment where an AI agent learns to triage customer support tickets — classifying priority, routing to the correct team, and drafting appropriate opening responses.

## Why This Environment?

Every company with a support team faces the same problem: tickets come in faster than humans can process them, and routing errors are costly. This environment models that exact challenge with 3 difficulty levels — from simple billing questions to disguised security incidents that require expert detection.

## Action Space

| Field | Type | Values |
|---|---|---|
| `priority` | string | `low`, `medium`, `high`, `critical` |
| `team` | string | `billing`, `technical`, `security`, `general` |
| `response_draft` | string | Opening reply to the customer |

## Observation Space

| Field | Type | Description |
|---|---|---|
| `ticket_id` | string | Unique ticket ID |
| `subject` | string | Ticket subject line |
| `body` | string | Full customer message |
| `customer_tier` | string | `free`, `pro`, or `enterprise` |
| `previous_tickets` | int | Prior contacts from this customer |
| `task_id` | string | Which task this ticket belongs to |
| `done` | bool | Episode complete flag |
| `reward` | float | Score 0.001–0.999 (null before step) |
| `feedback` | string | Grader explanation (empty before step) |

## Tasks

### Task 1 — Easy: Basic Billing Ticket Routing
Agent receives clear billing complaints and must route to the billing team with correct priority. Single-signal tickets. Expected score for a strong agent: **0.75–0.90**.

### Task 2 — Medium: Enterprise Escalation Handling
Agent handles angry enterprise customers. Must combine signals: customer tier, previous contacts, emotional tone, business impact. Response empathy is evaluated. Expected score: **0.60–0.80**.

### Task 3 — Hard: Disguised Security Incident Detection
Tickets look like ordinary bugs but are actually security incidents (data leaks, unauthorized access, authentication bypass). Agent must route to `security` (not `technical`), always set `critical` priority, and write a response that does NOT publicly acknowledge the security nature. Expected score: **0.40–0.65**.

## Reward Function

```
Total reward = priority_score + team_score + response_score

priority_score  (0.00 – 0.40):  correct priority = 0.40, partial credit for close
team_score      (0.00 – 0.40):  correct team = 0.40, adjacent team = 0.10, wrong = 0
response_score  (0.00 – 0.20):  keyword hits + no forbidden phrases
                                 forbidden phrase penalty: -0.20
final_score     strict (0, 1):  clamped to 0.001 – 0.999
```

## Setup & Usage

### Local Development (Colab or terminal)

```bash
pip install openenv-core fastapi uvicorn pydantic openai requests

# Start the server
uvicorn server.app:app --host 0.0.0.0 --port 7860

# In another terminal / cell, run inference
export API_BASE_URL="https://your-competition-endpoint"
export MODEL_NAME="your-model"
export HF_TOKEN="your-hf-token"
export ENV_URL="http://localhost:7860"
python inference.py
```

### Docker

```bash
docker build -t support-triage-env .
docker run -p 7860:7860 support-triage-env
```

### Quick API Test

```python
import requests

# Reset to task_easy
obs = requests.post("http://localhost:7860/reset", json={"task_id": "task_easy"}).json()
print(obs["subject"])

# Make a triage decision
result = requests.post("http://localhost:7860/step", json={
    "priority": "high",
    "team": "billing",
    "response_draft": "Thank you for reaching out. I apologize for the duplicate charge and will resolve this immediately."
}).json()
print(result["reward"], result["feedback"])
```

## Baseline Scores

| Task | Difficulty | Baseline Score |
|---|---|---|
| task_easy | Easy | ~0.82 |
| task_medium | Medium | ~0.68 |
| task_hard | Hard | ~0.48 |

## Project Structure

```
support-triage-env/
├── models.py           ← TriageAction, TicketObservation, TriageState
├── client.py           ← HTTP client wrapper
├── openenv.yaml        ← Environment manifest
├── inference.py        ← Baseline agent script
├── requirements.txt
├── Dockerfile
├── README.md
└── server/
    ├── app.py          ← FastAPI wiring (1 line)
    ├── environment.py  ← reset(), step(), state()
    ├── tasks.py        ← 30 hardcoded ticket scenarios
    └── graders.py      ← Deterministic scoring logic
```
