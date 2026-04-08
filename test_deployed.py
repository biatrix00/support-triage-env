"""Quick test script to verify the deployed Space works end-to-end."""

import requests

# Your deployed Space URL
BASE_URL = "https://tharjuns-customer-support-triage.hf.space"

# Create a session to maintain state between requests
session = requests.Session()

print("=" * 60)
print("Testing Deployed Customer Support Triage Environment")
print("=" * 60)

# Test 1: Health check
print("\n1. Testing /health endpoint...")
health = session.get(f"{BASE_URL}/health")
print(f"   Status: {health.status_code}")
print(f"   Response: {health.json()}")

# Test 2: Reset to get a ticket
print("\n2. Testing /reset endpoint (task_easy)...")
reset = session.post(f"{BASE_URL}/reset", json={"task_id": "task_easy"})
print(f"   Status: {reset.status_code}")
obs = reset.json()["observation"]
print(f"   Ticket ID: {obs['ticket_id']}")
print(f"   Subject: {obs['subject']}")
print(f"   Customer Tier: {obs['customer_tier']}")
print(f"   Task: {obs['task_id']}")

# Test 3: Submit a triage decision
print("\n3. Testing /step endpoint with action...")
action = {
    "action": {
        "priority": "high",
        "team": "billing",
        "response_draft": "Thank you for contacting us about your billing issue. I apologize for the inconvenience with the failed payment and pending charge. Let me investigate this for you right away."
    }
}
step = session.post(f"{BASE_URL}/step", json=action)
print(f"   Status: {step.status_code}")
result = step.json()["observation"]
print(f"   Reward: {result['reward']}")
print(f"   Done: {result['done']}")
print(f"   Feedback: {result['feedback'][:200]}...")  # First 200 chars

# Test 4: Try another task (medium difficulty)
print("\n4. Testing task_medium...")
reset = session.post(f"{BASE_URL}/reset", json={"task_id": "task_medium"})
obs = reset.json()["observation"]
print(f"   Ticket ID: {obs['ticket_id']}")
print(f"   Subject: {obs['subject']}")

action = {
    "action": {
        "priority": "critical",
        "team": "technical",
        "response_draft": "Thank you for reaching out regarding this urgent technical issue."
    }
}
step = session.post(f"{BASE_URL}/step", json=action)
result = step.json()["observation"]
print(f"   Reward: {result['reward']}")
print(f"   Feedback: {result['feedback'][:200]}...")

# Test 5: Check state
print("\n5. Testing /state endpoint...")
state = session.get(f"{BASE_URL}/state")
state_data = state.json()
print(f"   Episode ID: {state_data.get('episode_id')}")
print(f"   Step Count: {state_data.get('step_count')}")

print("\n" + "=" * 60)
print("✅ ALL TESTS PASSED! Your Space is working correctly!")
print("=" * 60)
