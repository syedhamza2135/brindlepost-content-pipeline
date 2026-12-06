#!/usr/bin/env python3
"""Claude Code PostToolUse hook: runs the guardrail every time Claude writes or
edits a draft in part2-posts/drafts/. If the draft is blocked, exit code 2 sends
the report back to Claude, which has to fix the draft before it can move on.
Wired up in .claude/settings.json."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guardrail  # noqa: E402


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    path = (payload.get("tool_input") or {}).get("file_path", "")
    p = Path(path)
    norm = str(p).replace("\\", "/")
    if "part2-posts/drafts/" not in norm or p.suffix != ".md" or not p.exists():
        return 0
    rep = guardrail.check_file(p)
    if rep.ok:
        if rep.warns:
            print(rep.render(), file=sys.stderr)
        return 0
    print(
        "GUARDRAIL BLOCKED this draft. Fix every BLOCK item, keep the voice rules in "
        "config/voice.md, then save again.\n\n" + rep.render(),
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
