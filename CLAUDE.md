# Brindlepost content pipeline (First Epic challenge, fictional company)

You are working in the content pipeline for Brindlepost, a fictional B2B company (investor-update software for seed/Series A founders and small venture funds). The founder, Dana Whitlock, is fictional too. Everything you produce is a draft for Dana's approval. Nothing is ever published.

## Sources of truth
- `fixtures/FIXTURE-polaris-company-brief.md`: the company brief. The only source of facts about Brindlepost.
- `config/facts.json`: the facts a draft may state, the banned claims and the format limits.
- `config/voice.md`: how Dana writes.
- `config/banlist.json`: AI-writing tells the guardrail blocks or warns on.
- `part1-research/research.md`: audience observations with links (IDs F*, V*, S*). Any market statistic in a post must come from here.
- `part1-research/topic-slate.md`: the topics, the starting audience (funds first) and the topics we will not write.

## Workflow
- `/draft-post <topic-id>`: draft a post for a slate topic (drafter subagent, then guardrail, then reviewer subagent).
- `/readout [csv]`: rebuild the results tables and chart from a results CSV and write the diagnosis from the numbers.
- `python tools/guardrail.py <file or folder>`: check drafts at any time.
- A PostToolUse hook runs the guardrail on every write to `part2-posts/drafts/`. If it exits with a block, fix every BLOCK item and save again. Do not argue with the guardrail, and do not edit `config/` to get a draft through.

## Hard rules
1. Never invent customers, customer counts, testimonials, quotes, dates, named people or outcomes.
2. Never state a number about Brindlepost, its users or time saved. Dana's "saves founders 10 hours a month" line is banned: no study supports it.
3. Every number in a draft is declared in front matter as `illustrative` (advice) or `sourced` (market statistic, with a URL that is in research.md).
4. Never set `status` to anything but `draft` or `revise`. Only a human running `python tools/approve.py <draft> --by <name>` can mark a draft `ready-for-dana`. You are not allowed to run that script.
5. No gated offers. The asset goes in the first comment, given away in full; the post closes with one question for the buyer. The product appears only in the first comment, as one factual line.
6. Stop after three failed guardrail attempts on the same draft and report what keeps failing, instead of trying a fourth time.
