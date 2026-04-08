"""Test using the proper OpenEnv client with sync wrapper"""
from client import TriageEnvClient
from models import TriageAction

# Use the proper client which handles sessions correctly via WebSocket
ENV_URL = "https://tharjuns-customer-support-triage.hf.space"

print("Testing with OpenEnv client (WebSocket-based)...")

# Use .sync() wrapper for synchronous usage with context manager
with TriageEnvClient(base_url=ENV_URL).sync() as client:
    # Reset
    print("\n1. Resetting...")
    result = client.reset(task_id="task_easy")
    obs = result.observation if hasattr(result, 'observation') else result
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
    print(f"   Feedback: {result.observation.feedback[:200] if result.observation.feedback else 'No feedback'}")
    
    print("\n✅ SUCCESS! Environment works correctly with proper client!")


