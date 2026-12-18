import json
import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[3]
data = json.loads(sys.stdin.read() or "{}")

if data.get("stop_hook_active"):
    print(json.dumps({"continue": True}))
    raise SystemExit(0)

backend = PROJECT / "backend"
if not backend.exists():
    print(json.dumps({"continue": True}))
    raise SystemExit(0)

proc = subprocess.run(
    [sys.executable, "-m", "pytest", "-q", "-x", "--no-header", "-p", "no:cacheprovider"],
    cwd=backend,
    capture_output=True,
    text=True,
    timeout=280,
)
if proc.returncode in (0, 5):
    print(json.dumps({"continue": True}))
else:
    tail = "\n".join((proc.stdout + proc.stderr).strip().splitlines()[-40:])
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "Stop",
        "decision": "block",
        "reason": "TESTS ON STOP: pytest failed. Fix the suite before finishing.\n\n" + tail,
    }}))
