import openenv.core
import sys

print("OpenEnv core modules:")
for attr in dir(openenv.core):
    if not attr.startswith('_'):
        print(f"  - {attr}")

print("\nLooking for client classes:")
for attr in dir(openenv.core):
    if 'client' in attr.lower():
        print(f"  ✓ {attr}")

# Try to find the correct import
try:
    from openenv.core import GenericEnvClient
    print("\n✓ GenericEnvClient found!")
except ImportError as e:
    print(f"\n✗ GenericEnvClient not found: {e}")

try:
    from openenv.core.http_env_client import HTTPEnvClient
    print("✓ HTTPEnvClient found!")
except ImportError as e:
    print(f"✗ HTTPEnvClient not found: {e}")

# Check for alternative imports
try:
    from openenv import GenericEnvClient
    print("✓ GenericEnvClient in openenv root!")
except ImportError as e:
    print(f"✗ GenericEnvClient not in root: {e}")
