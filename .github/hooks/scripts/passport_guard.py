import json
import re
import sys

# Broad pattern guard for common passport-number shapes; this is a safety net, not a validator.
PASSPORT_PATTERN = re.compile(r"\b[A-Z][0-9]{7}\b|\b[A-Z]{2}[0-9]{7}\b")
data = json.loads(sys.stdin.read() or "{}")
tool_name = data.get("tool_name", "")
tool_input = data.get("tool_input", {})


def strings(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [part for item in value.values() for part in strings(item)]
    if isinstance(value, list):
        return [part for item in value for part in strings(item)]
    return []


text = "\n".join(strings(tool_input))
is_write = any(word in tool_name.lower() for word in ("file", "edit", "patch"))
if is_write and PASSPORT_PATTERN.search(text):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": "PASSPORT GUARD: write blocked because the content resembles a passport number. Use synthetic non-personal data.",
    }}))
else:
    print(json.dumps({"continue": True}))
