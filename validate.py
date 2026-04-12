#!/usr/bin/env python3
"""
Pre-submission validation script for Meta x SST Hackathon.
Checks all requirements before deploying to HuggingFace Space.
"""

import os
import sys
import json
from pathlib import Path

def check_file_exists(filepath, required=True):
    """Check if a file exists."""
    exists = Path(filepath).exists()
    status = "✅" if exists else ("❌" if required else "⚠️")
    print(f"{status} {filepath}: {'Found' if exists else 'Missing'}")
    return exists

def check_openenv_yaml():
    """Validate openenv.yaml structure."""
    print("\n📋 Validating openenv.yaml...")
    try:
        import yaml
        with open("openenv.yaml", "r") as f:
            config = yaml.safe_load(f)
        
        required_fields = ["name", "version", "description", "tasks", "action_space", "observation_space"]
        for field in required_fields:
            if field in config:
                print(f"  ✅ {field}: present")
            else:
                print(f"  ❌ {field}: MISSING")
                return False
        
        # Check tasks
        tasks = config.get("tasks", [])
        if len(tasks) >= 3:
            print(f"  ✅ Tasks: {len(tasks)} defined")
            for task in tasks:
                print(f"     - {task.get('id')}: {task.get('difficulty')}")
        else:
            print(f"  ❌ Tasks: Only {len(tasks)} (need 3+)")
            return False
        
        return True
    except Exception as e:
        print(f"  ❌ Error reading openenv.yaml: {e}")
        return False

def check_inference_logs():
    """Check that inference.py has proper log structure."""
    print("\n📊 Checking inference.py log structure...")
    try:
        with open("inference.py", "r") as f:
            content = f.read()
        
        required_logs = ["[START]", "[STEP]", "[END]"]
        for log_type in required_logs:
            if log_type in content:
                print(f"  ✅ {log_type} logs: present")
            else:
                print(f"  ❌ {log_type} logs: MISSING")
                return False

        strict_markers = [
            "reward={reward:.3f}",
            "fallback_reward = 0.001",
            "score={avg_score:.3f}",
            "min(0.999, max(0.001, avg_score))",
        ]
        for marker in strict_markers:
            if marker not in content:
                print(f"  ❌ Strict score marker missing in inference.py: {marker}")
                return False
        print("  ✅ Strict score markers: present")
        
        # Check no hardcoded secrets
        if "hf_" in content.lower() and 'os.environ.get("HF_TOKEN")' not in content:
            print("  ⚠️  WARNING: Possible hardcoded HF token detected!")
            return False
        
        return True
    except Exception as e:
        print(f"  ❌ Error reading inference.py: {e}")
        return False

def check_task_tickets():
    """Check that tasks.py has sufficient tickets."""
    print("\n🎫 Checking ticket data...")
    try:
        # Import without running
        import importlib.util
        spec = importlib.util.spec_from_file_location("tasks", "server/tasks.py")
        tasks = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tasks)
        
        TASKS = tasks.TASKS
        total_tickets = 0
        
        for task_id, task_data in TASKS.items():
            ticket_count = len(task_data.get("tickets", []))
            total_tickets += ticket_count
            print(f"  ✅ {task_id}: {ticket_count} tickets")
        
        if total_tickets >= 30:
            print(f"  ✅ Total tickets: {total_tickets} (minimum: 30)")
            return True
        else:
            print(f"  ❌ Total tickets: {total_tickets} (need 30+)")
            return False
            
    except Exception as e:
        print(f"  ❌ Error loading tasks.py: {e}")
        return False

def check_graders():
    """Check that graders return strict (0, 1) scores."""
    print("\n🎯 Checking grader logic...")
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("graders", "server/graders.py")
        graders = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(graders)
        
        # Test with dummy data
        test_action = {
            "priority": "high",
            "team": "billing",
            "response_draft": "Thank you for contacting us."
        }
        test_ground_truth = {
            "priority": "high",
            "team": "billing",
            "required_keywords": ["thank"],
            "forbidden_phrases": [],
            "priority_scores": {"critical": 0.2, "high": 0.4, "medium": 0.2, "low": 0.0}
        }
        
        result = graders.grade(test_action, test_ground_truth)
        
        if "total" in result and 0.0 < result["total"] < 1.0:
            print(f"  ✅ Grader returns strict-range score: {result['total']}")
            return True
        else:
            print(f"  ❌ Grader score not in strict (0,1): {result.get('total')}")
            return False
            
    except Exception as e:
        print(f"  ❌ Error testing grader: {e}")
        return False

def main():
    print("="*60)
    print("🔍 PRE-SUBMISSION VALIDATION")
    print("   Meta x SST Hackathon - Customer Support Triage")
    print("="*60)
    
    checks = []
    
    # File existence checks
    print("\n📁 Checking required files...")
    checks.append(check_file_exists("openenv.yaml", required=True))
    checks.append(check_file_exists("inference.py", required=True))
    checks.append(check_file_exists("models.py", required=True))
    checks.append(check_file_exists("Dockerfile", required=True))
    checks.append(check_file_exists("requirements.txt", required=True))
    checks.append(check_file_exists("README.md", required=True))
    checks.append(check_file_exists("server/app.py", required=True))
    checks.append(check_file_exists("server/environment.py", required=True))
    checks.append(check_file_exists("server/tasks.py", required=True))
    checks.append(check_file_exists("server/graders.py", required=True))
    
    # Structural checks
    checks.append(check_openenv_yaml())
    checks.append(check_inference_logs())
    checks.append(check_task_tickets())
    checks.append(check_graders())
    
    # Summary
    print("\n" + "="*60)
    passed = sum(checks)
    total = len(checks)
    
    if passed == total:
        print(f"✅ ALL CHECKS PASSED ({passed}/{total})")
        print("\n🚀 READY TO DEPLOY TO HUGGING FACE SPACE!")
        print("\nNext steps:")
        print("1. Create Space on https://huggingface.co/spaces")
        print("2. Set environment secrets: API_BASE_URL, MODEL_NAME, HF_TOKEN")
        print("3. Push code to Space")
        print("4. Verify /health endpoint returns 200")
        print("5. Submit Space URL to hackathon")
        print("\nSee DEPLOYMENT.md for detailed instructions.")
        return 0
    else:
        print(f"❌ {total - passed} CHECK(S) FAILED ({passed}/{total} passed)")
        print("\n⚠️  Fix issues before deploying!")
        return 1

if __name__ == "__main__":
    sys.exit(main())
