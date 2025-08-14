#!/usr/bin/env python3
import subprocess
import sys

# Run the production demo
result = subprocess.run([sys.executable, "scripts/run_production_test.py"], 
                       capture_output=True, text=True)

print("CINEVO PRODUCTION SYSTEM OUTPUT:")
print("=" * 60)
print(result.stdout)

if result.stderr:
    print("\nERRORS/WARNINGS:")
    print(result.stderr)

print(f"\nExit code: {result.returncode}")
