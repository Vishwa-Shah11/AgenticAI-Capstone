import json
import re
import sys

PATTERNS = [
    r"sk-[A-Za-z0-9]{20,}",
    r"AIza[0-9A-Za-z\-_]{30,}",
    r"gh[pousr]_[A-Za-z0-9]{30,}",
    r"sk-ant-[A-Za-z0-9\-_]{20,}",
    r"(?i)(api[_-]?key|secret|password|token)\s*[=:]\s*['\"][^'\"\s]{8,}['\"]",
]
ALLOWED_SUFFIXES = (".env.example", "secret_guard.py")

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
target = " ".join(str(v) for k, v in tool_input.items() if k in ("filePath", "path", "file"))
is_write = any(word in tool_name.lower() for word in ("file", "edit", "patch"))

if is_write and not target.endswith(ALLOWED_SUFFIXES) and any(re.search(p, text) for p in PATTERNS):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": "SECRET GUARD: this write resembles a credential. Read secrets from .env through settings; do not write the value into a file.",
    }}))
else:
    print(json.dumps({"continue": True}))
