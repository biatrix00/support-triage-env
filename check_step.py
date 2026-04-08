"""Check step response status"""
import requests

session = requests.Session()
BASE_URL = "https://tharjuns-customer-support-triage.hf.space"

# Reset
print("Resetting...")
resp = session.post(f"{BASE_URL}/reset", json={"task_id": "task_easy"})
print(f"Reset status: {resp.status_code}")

# Step
print("\nStepping...")
action = {
    "action": {
        "priority": "high",
        "team": "billing",
        "response_draft": "Thank you"
    }
}
resp = session.post(f"{BASE_URL}/step", json=action)
print(f"Step status: {resp.status_code}")
print(f"Step response text: {resp.text[:500]}")
