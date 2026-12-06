---
name: draft-post
description: Draft a Brindlepost LinkedIn post for a topic on the slate, run the guardrail, get an independent review, and leave it for a human to approve. Use when asked to draft, redraft or test a post.
argument-hint: <topic-id, e.g. T2> [post id] [notes]
---

# Draft a post

Arguments: $ARGUMENTS

1. Read the topic's entry in `part1-research/topic-slate.md`. If the topic is under "Topics we won't write about", stop and say why instead of drafting.
2. Delegate to the **drafter** subagent with the topic ID, the post id (default: `post-<topic>-<n>`) and any notes. It writes `part2-posts/drafts/<id>.md`.
3. The PostToolUse hook runs the guardrail on every save. When the drafter returns, run `python tools/guardrail.py part2-posts/drafts/<id>.md` yourself and confirm it passes. If it is still blocked after the drafter's three attempts, stop and report the failing rules to the user.
4. Delegate to the **post-reviewer** subagent. If its verdict is "Send back to drafter", give the drafter that one fix and repeat steps 2 to 4 once.
5. Report to the user: the draft path, the guardrail result, the reviewer's verdict and anything you'd want a human to look at. Then remind them that only a human can mark it ready:
   `python tools/approve.py part2-posts/drafts/<id>.md --by "<name>"`

Never run approve.py yourself and never edit `config/` to make a draft pass.
