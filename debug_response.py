"""Debug what the env is returning"""
import requests
import json

env_session = requests.Session()
BASE_URL = "https://tharjuns-customer-support-triage.hf.space"

# Reset
resp = env_session.post(f"{BASE_URL}/reset", json={"task_id": "task_easy"})
print(f"Status: {resp.status_code}")
print(f"Response: {json.dumps(resp.json(), indent=2)}")
