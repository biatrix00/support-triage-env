#!/usr/bin/env python3
"""Test if client.py imports correctly."""

print("Testing client import...")
try:
    from client import TriageEnvClient
    print("✓ TriageEnvClient imported successfully!")
    
    from models import TriageAction, TicketObservation
    print("✓ Models imported successfully!")
    
    print("\nClient class:", TriageEnvClient)
    print("Action class:", TriageAction)
    print("Observation class:", TicketObservation)
    print("\n✅ All imports working!")
    
except Exception as e:
    print(f"✗ Import failed: {e}")
    import traceback
    traceback.print_exc()
