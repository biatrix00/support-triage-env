"""Test the deployed environment WITHOUT calling expensive LLM APIs"""
import requests

ENV_URL = "https://tharjuns-customer-support-triage.hf.space"
session = requests.Session()

print("=" * 60)
print("Testing Customer Support Triage Environment")
print("=" * 60)

for task_id in ["task_easy", "task_medium", "task_hard"]:
    print(f"\n{'='*60}")
    print(f"Testing {task_id}")
    print('='*60)
    
    # Reset
    reset_resp = session.post(f"{ENV_URL}/reset", json={"task_id": task_id})
    obs = reset_resp.json()["observation"]
    
    print(f"\n📋 Ticket: {obs['ticket_id']}")
    print(f"   Subject: {obs['subject']}")
    print(f"   Tier: {obs['customer_tier']}")
    print(f"   Body: {obs['body'][:100]}...")
    
    # Create a simple rule-based action
    if "billing" in obs['subject'].lower() or "payment" in obs['subject'].lower() or "charge" in obs['subject'].lower():
        team = "billing"
        priority = "high"
    elif "security" in obs['subject'].lower() or "data" in obs['body'].lower():
        team = "security"
        priority = "critical"
    else:
        team = "technical"
        priority = "medium"
    
    action = {
        "action": {
            "priority": priority,
            "team": team,
            "response_draft": f"Thank you for contacting us about {obs['subject']}. We're looking into this for you."
        }
    }
    
    # Step
    step_resp = session.post(f"{ENV_URL}/step", json=action)
    result = step_resp.json()["observation"]
    
    print(f"\n✅ Action: priority={priority}, team={team}")
    print(f"   Reward: {result['reward']:.2f}")
    print(f"   Done: {result['done']}")
    print(f"   Feedback: {result['feedback'][:200]}...")

print("\n" + "="*60)
print("✅ ENVIRONMENT IS WORKING!")
print("="*60)
print("\nNote: For actual competition, judges will provide:")
print("  - API_BASE_URL (their LLM endpoint)")
print("  - MODEL_NAME (model to use)")
print("  - API credentials")
print("\nYour environment will work with their inference runner!")
