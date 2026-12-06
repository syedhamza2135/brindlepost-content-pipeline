#!/usr/bin/env python3
"""Approval gate: the only way a draft becomes "ready-for-dana".

    python tools/approve.py part2-posts/drafts/post-01-quiet-company-A.md --by "Hamza"

1. Re-runs the guardrail. Any BLOCK item -> refused, nothing changes.
2. Requires a named human reviewer (--by). The agent cannot approve its own work:
   the Claude Code project denies this script in .claude/settings.json.
3. Writes a copy to part2-posts/ready/ with status ready-for-dana, the reviewer,
   a timestamp and a hash of the text. If anyone edits the text afterwards, the
   guardrail sees the hash mismatch and blocks it again.
4. Appends a line to logs/approvals.log.

"Ready" means ready for Dana's approval. Nothing is ever published from here.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guardrail  # noqa: E402

ROOT = guardrail.ROOT


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Mark a draft ready for the founder's approval")
    ap.add_argument("draft")
    ap.add_argument("--by", required=True, help="name of the human reviewer")
    ap.add_argument("--note", default="", help="optional reviewer note")
    args = ap.parse_args(argv)

    src = Path(args.draft)
    rep = guardrail.check_file(src)
    print(rep.render())
    if not rep.ok:
        print("\nREFUSED: fix the BLOCK items above, then approve again.")
        return 1
    if rep.warns and not args.note:
        print("\nREFUSED: there are warnings. Re-run with --note saying why each warning is acceptable.")
        return 1

    text = src.read_text(encoding="utf-8")
    meta, body = guardrail.parse_draft(text)
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    h = guardrail.body_hash(body)

    lines = text.split("\n")
    end = lines.index("---", 1)
    head = [l for l in lines[1:end] if not l.startswith(("status:", "approved_by:", "approved_at:", "approval_hash:", "review_note:"))]
    head += [
        "status: ready-for-dana",
        f"approved_by: {args.by}",
        f"approved_at: {now}",
        f"approval_hash: {h}",
    ]
    if args.note:
        head.append(f"review_note: {args.note}")
    out = "---\n" + "\n".join(head) + "\n---\n\n" + body.strip() + "\n"

    dest = ROOT / "part2-posts" / "ready" / src.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")

    log = ROOT / "logs" / "approvals.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"at": now, "file": src.name, "by": args.by, "hash": h, "warnings": len(rep.warns), "note": args.note}) + "\n")

    print(f"\nAPPROVED by {args.by}: {dest.relative_to(ROOT)} is ready for Dana's sign-off (nothing is published).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
