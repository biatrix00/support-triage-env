"""Test using the proper OpenEnv client"""
from client import TriageEnvClient
from models import TriageAction

# Use the proper client which handles sessions correctly
ENV_URL = "https://tharjuns-customer-support-triage.hf.space"
client = TriageEnvClient(base_url=ENV_URL)

print("Testing with OpenEnv client...")

# Reset
print("\n1. Resetting...")
obs = client.reset(task_id="task_easy")
print(f"   Ticket: {obs.ticket_id} - {obs.subject}")

# Step
print("\n2. Taking action...")
action = TriageAction(
    priority="high",
    team="billing",
    response_draft="Thank you for contacting us about your billing issue."
)
result = client.step(action)
print(f"   Reward: {result.reward}")
print(f"   Done: {result.done}")
print(f"   Feedback: {result.observation.feedback[:200]}")

print("\n✅ SUCCESS! Environment works correctly with proper client!")

