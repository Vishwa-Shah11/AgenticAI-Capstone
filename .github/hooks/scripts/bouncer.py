import json
import re
import sys

DELETE_WORDS = re.compile(
    r"\b(rm|rmdir|del|erase|remove-item)\b|git\s+push\b.*--force|\b(drop\s+(table|database)|truncate)\b",
    re.IGNORECASE,
)
data = json.loads(sys.stdin.read() or "{}")
tool_name = data.get("tool_name", "")
tool_input = data.get("tool_input", {})
command = " ".join(str(v) for v in tool_input.values())

if ("terminal" in tool_name.lower() or "powershell" in tool_name.lower()) and DELETE_WORDS.search(command):

    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": "BOUNCER: destructive or forceful terminal command blocked.",
    }}))
else:
    print(json.dumps({"continue": True}))
