#!/usr/bin/env python3
"""Stop hook: ask the agent, once per session, to capture judgements before it stops.

Claude Code passes the hook a JSON object on stdin (session_id, stop_hook_active, transcript_path).
Printing {"decision": "block", "reason": ...} makes the agent continue with that reason as its next step.
It asks once per session only, and never when the agent is already continuing because of a stop hook.
"""
import json
import sys
import tempfile
from pathlib import Path

data = json.load(sys.stdin)
if data.get("stop_hook_active"):
    sys.exit(0)
marker = Path(tempfile.gettempdir()) / f"sigdec-captured-{data.get('session_id', 'x')}"
if marker.exists():
    sys.exit(0)
marker.write_text("1")
print(json.dumps({"decision": "block", "reason":
    "Before stopping: use the sig-dec-capture skill once on this session's messages. "
    "If nothing was a judgement, correction, preference or sounds-decided line, say so in one line and stop."}))
