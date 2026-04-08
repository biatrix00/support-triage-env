"""
Comprehensive test script to validate the environment meets all hackathon criteria.
"""
import sys
import time
import requests
import json
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test that all required modules can be imported."""
    print("\n🔍 Testing imports...")
    try:
        from models import TriageAction, TicketObservation, TriageState
        print("  ✅ models.py imports OK")
        
        from server.tasks import TASKS
        print(f"  ✅ server/tasks.py imports OK - Found {len(TASKS)} tasks")
        
        from server.graders import grade
        print("  ✅ server/graders.py imports OK")
        
        from server.environment import TriageEnvironment
        print("  ✅ server/environment.py imports OK")
        
        return True, TASKS
    except Exception as e:
        print(f"  ❌ Import failed: {e}")
        return False, None

def test_task_structure(TASKS):
    """Validate task structure and ticket count."""
    print("\n🎫 Testing task structure...")
    total_tickets = 0
    
    required_tasks = ["task_easy", "task_medium", "task_hard"]
    for task_id in required_tasks:
        if task_id not in TASKS:
            print(f"  ❌ Missing required task: {task_id}")
            return False
        
        task = TASKS[task_id]
        ticket_count = len(task.get("tickets", []))
        total_tickets += ticket_count
        print(f"  ✅ {task_id}: {ticket_count} tickets")
        
        # Check a sample ticket structure
        if ticket_count > 0:
            sample = task["tickets"][0]
            required_fields = ["ticket_id", "subject", "body", "customer_tier", "previous_tickets", "ground_truth"]
            for field in required_fields:
                if field not in sample:
                    print(f"  ❌ {task_id} ticket missing field: {field}")
                    return False
    
    if total_tickets < 30:
        print(f"  ❌ Total tickets: {total_tickets} (need 30+)")
        return False
    
    print(f"  ✅ Total tickets: {total_tickets}")
    return True

def test_graders():
    """Test that graders work correctly."""
    print("\n🎯 Testing graders...")
    try:
        from server.graders import grade
        
        # Test case 1: Perfect score
        action = {
            "priority": "high",
            "team": "billing",
            "response_draft": "Thank you for contacting us about the charge issue. We will investigate immediately."
        }
        ground_truth = {
            "priority": "high",
            "team": "billing",
            "required_keywords": ["thank", "charge"],
            "forbidden_phrases": [],
            "priority_scores": {"critical": 0.2, "high": 0.4, "medium": 0.2, "low": 0.0}
        }
        
        result = grade(action, ground_truth)
        
        if not (0.0 <= result["total"] <= 1.0):
            print(f"  ❌ Grader score out of range: {result['total']}")
            return False
        
        print(f"  ✅ Grader returns score in [0.0, 1.0]: {result['total']:.3f}")
        print(f"     Priority: {result['priority_score']:.2f}, Team: {result['team_score']:.2f}, Response: {result['response_score']:.2f}")
        
        # Test case 2: Wrong answer
        action_wrong = {
            "priority": "low",
            "team": "technical",
            "response_draft": "ok"
        }
        
        result_wrong = grade(action_wrong, ground_truth)
        if result_wrong["total"] >= result["total"]:
            print(f"  ⚠️  Warning: Wrong answer scored as high as correct answer")
        else:
            print(f"  ✅ Wrong answer gets lower score: {result_wrong['total']:.3f}")
        
        return True
    except Exception as e:
        print(f"  ❌ Grader test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_environment_logic():
    """Test environment reset/step logic without server."""
    print("\n🔧 Testing environment logic...")
    try:
        from server.environment import TriageEnvironment
        from models import TriageAction
        
        env = TriageEnvironment()
        
        # Test reset
        obs = env.reset("task_easy")
        print(f"  ✅ reset() works - Got ticket: {obs.ticket_id}")
        
        # Test step
        action = TriageAction(
            priority="high",
            team="billing",
            response_draft="Thank you for contacting us."
        )
        result = env.step(action)
        
        if result.reward is None:
            print(f"  ❌ step() returned None reward")
            return False
        
        if not (0.0 <= result.reward <= 1.0):
            print(f"  ❌ Reward out of range: {result.reward}")
            return False
        
        print(f"  ✅ step() works - Reward: {result.reward:.3f}, Done: {result.done}")
        
        # Test state
        state = env.state
        print(f"  ✅ state() works - Episode: {state.episode_id}, Steps: {state.step_count}")
        
        return True
    except Exception as e:
        print(f"  ❌ Environment test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_openenv_yaml():
    """Validate openenv.yaml structure."""
    print("\n📋 Testing openenv.yaml...")
    try:
        import yaml
        with open("openenv.yaml", "r") as f:
            config = yaml.safe_load(f)
        
        required_fields = ["name", "version", "description", "tasks", "action_space", "observation_space", "reward"]
        for field in required_fields:
            if field not in config:
                print(f"  ❌ Missing field: {field}")
                return False
            print(f"  ✅ {field}: present")
        
        # Check tasks
        if len(config.get("tasks", [])) < 3:
            print(f"  ❌ Need 3+ tasks, found {len(config.get('tasks', []))}")
            return False
        
        print(f"  ✅ openenv.yaml valid with {len(config['tasks'])} tasks")
        return True
    except Exception as e:
        print(f"  ❌ openenv.yaml validation failed: {e}")
        return False

def test_inference_script():
    """Validate inference.py structure."""
    print("\n📊 Testing inference.py...")
    try:
        with open("inference.py", "r") as f:
            content = f.read()
        
        # Check required patterns
        checks = {
            "OpenAI Client": "from openai import OpenAI" in content,
            "[START] logs": "[START]" in content,
            "[STEP] logs": "[STEP]" in content,
            "[END] logs": "[END]" in content,
            "API_BASE_URL": "API_BASE_URL" in content,
            "MODEL_NAME": "MODEL_NAME" in content,
            "HF_TOKEN": "HF_TOKEN" in content,
            "No hardcoded tokens": "hf_" not in content.lower() or 'os.environ.get("HF_TOKEN")' in content,
        }
        
        all_passed = True
        for check, passed in checks.items():
            if passed:
                print(f"  ✅ {check}")
            else:
                print(f"  ❌ {check}")
                all_passed = False
        
        return all_passed
    except Exception as e:
        print(f"  ❌ inference.py check failed: {e}")
        return False

def main():
    print("="*60)
    print("🔍 COMPREHENSIVE ENVIRONMENT VALIDATION")
    print("   Meta x SST Hackathon - Support Triage")
    print("="*60)
    
    results = []
    
    # Test imports
    success, TASKS = test_imports()
    results.append(("Imports", success))
    if not success:
        print("\n❌ FAILED: Cannot proceed without successful imports")
        return False
    
    # Test task structure
    results.append(("Task Structure", test_task_structure(TASKS)))
    
    # Test graders
    results.append(("Graders", test_graders()))
    
    # Test environment logic
    results.append(("Environment Logic", test_environment_logic()))
    
    # Test openenv.yaml
    results.append(("OpenEnv YAML", test_openenv_yaml()))
    
    # Test inference.py
    results.append(("Inference Script", test_inference_script()))
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for test_name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{status}: {test_name}")
    
    print("="*60)
    
    if passed == total:
        print(f"✅ ALL TESTS PASSED ({passed}/{total})")
        print("\n🚀 READY FOR DEPLOYMENT!")
        print("\nNext steps:")
        print("1. Deploy to HuggingFace Space")
        print("2. Set HF_TOKEN secret in Space settings")
        print("3. Test /health and /reset endpoints")
        print("4. Submit Space URL to hackathon")
        return True
    else:
        print(f"❌ {total - passed} TEST(S) FAILED ({passed}/{total} passed)")
        print("\n⚠️  Fix issues before deploying")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
