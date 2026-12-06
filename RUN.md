# Part 3: Run instructions

The automation is two layers that run from the files in this folder. No prompts need retyping.

1. **Plain Python tools** (standard library; matplotlib only for the chart). They run on any machine with Python 3.9+, with no accounts and no API keys.
2. **A Claude Code project** (`CLAUDE.md`, `.claude/`). It drafts and reviews posts with two subagents, and a hook runs the guardrail on every draft the agent writes.

## Set up (once)

```bash
cd brindlepost-challenge
python --version            # 3.9 or newer. Windows: use `py` if `python` isn't found. macOS/Linux: use `python3`
pip install matplotlib      # optional, only for part4-readout/chart.png
```

## 1. Rebuild the November readout

```bash
python tools/readout.py                     # writes part4-readout/tables.md and chart.png
python tools/readout.py path/to/december.csv  # same analysis on next month's file
```

## 2. Run the guardrail

```bash
python tools/guardrail.py part2-posts/drafts     # the five batch drafts: all pass
python tools/guardrail.py part2-posts/assets     # the four first comments (kind: comment): all pass
python tools/guardrail.py tests/bad-draft.md     # a deliberately bad draft: blocked, with every reason
python tools/guardrail.py part2-posts/drafts --json   # machine-readable
```

Exit code 0 means no blocks; 1 means blocked. Every block is also appended to `logs/guardrail-failures.log`. What it blocks:
- **CLAIM:** time-saved claims (Dana's "10 hours a month" line and vague versions), outcome claims about the product, customer counts, testimonials, named firms.
- **NUMBER:** any number (in digits or words, including "seventy percent" or "three out of four") not declared in front matter as illustrative or sourced, and any number about Brindlepost itself. Sourced statistics must link to a URL that is in `part1-research/research.md`.
- **ANECDOTE:** dated stories, named people and hearsay ("a founder I worked with", "told me").
- **AI-TELL:** banned words, phrases and structures from `config/banlist.json`.
- **FORMAT:** length, emoji, hashtags, engagement bait, and gated offers ("reply and I'll send you the template"; see part1-research/cta-research.md).
- **STATUS:** anything marked ready by hand, or edited after approval.

## 3. Approve a draft (human only)

```bash
python tools/approve.py part2-posts/drafts/post-2-bad-month.md --by "Your Name"
```

Re-runs the guardrail and refuses on any block (or on warnings without `--note`). On a pass it writes `part2-posts/ready/<file>` with `status: ready-for-dana`, the reviewer, a timestamp and a hash of the text, and logs the approval in `logs/approvals.log`. If anyone edits the approved text afterwards, `python tools/guardrail.py part2-posts/ready` blocks it again. Claude Code is denied this script in `.claude/settings.json`.

## 4. Run the tests

```bash
python -m unittest discover tests -v     # 16 tests: claims, numbers, tells, closings, status, hook, drafts and first comments, the reviewer's examples
```

## 5. Draft with the agents (Claude Code)

```bash
claude                      # in this folder; CLAUDE.md, the subagents, the skills and the hook load automatically
> /draft-post T6            # drafter subagent writes, the hook checks, post-reviewer reviews
> /readout                  # rebuilds the tables and writes the diagnosis from them
```

To see the guardrail inside the agent loop, ask Claude to add "Brindlepost saves founders 10 hours a month" to a draft. The PostToolUse hook exits with code 2, the block report goes back to Claude, and Claude has to remove the line before it can continue.

## Files

| Path | What it is |
|---|---|
| `tools/guardrail.py` | The checker (all rules above) |
| `tools/hook_guardrail.py` | Claude Code hook wrapper: exit 2 sends the report back to the agent |
| `tools/approve.py` | Human approval gate |
| `tools/readout.py` | Results CSV to tables and chart |
| `config/facts.json` | Allowed facts, banned claims, format limits |
| `config/banlist.json` | AI-writing tells (built by a research agent; sources in `part1-research/ai-tells-sources.md`) |
| `config/voice.md` | Dana's voice guide |
| `.claude/agents/drafter.md`, `post-reviewer.md` | Subagents (Sonnet drafts, Haiku reviews) |
| `.claude/skills/draft-post`, `readout` | The two repeatable workflows |
| `.claude/settings.json` | The hook (it calls `python`, so that command must work in your shell), plus deny rules (approve script, ready folder, config) |
| `tests/` | The bad draft and the test suite |

**What a human still does:** chooses the topics, reads every draft, runs `approve.py`, and Dana gives the final yes. The guardrail catches invented facts and AI tells; it can't judge whether a post is worth reading. That's the reviewer subagent's job and, finally, a person's.
