# Brindlepost: one content cycle (First Epic Workflow Challenge)

> **Ownership & use.** © 2026 Syed Hamza Hussnain. All rights reserved. This is a
> personal portfolio piece, produced as an **unpaid** work sample for the First Epic
> "Brindlepost" challenge. You're welcome to read it to evaluate my work. It may **not**
> be reused, adapted or delivered to any client or third party, in whole or in part,
> without my prior written permission and a compensation agreement. See [LICENSE](LICENSE).

**Brindlepost and its founder, Dana Whitlock, are fictional.** The company and the brief
were written by First Epic for this challenge. Before starting, I searched for a real
company or founder with either name and found none (the nearest real name is Bundlepost,
an unrelated social-media tool). Nothing here is client work, and nothing has been published.

**Author:** Syed Hamza Hussnain · [syedhamza.xyz](https://syedhamza.xyz) · [github.com/syedhamza2135](https://github.com/syedhamza2135)

## The short version

- **Starting audience: small funds.** They pay, November's fund how-to (P07) had the month's best profile-visit rate, and LPs now judge Fund I and Fund II managers on reporting ([topic-slate.md](part1-research/topic-slate.md)).
- **November's main problem:** half the posts were product announcements (0 demos), and the meme took 46% of impressions from the wrong people. All three demos came from teaching or opinion posts posted on Monday mornings ET; two of the three named their reader in the title ([readout.md](part4-readout/readout.md)).
- **The batch:** four teaching posts, three for funds and one for founders that funds can forward, plus an A/B pair testing whether naming the reader in line one trades reach for qualified conversations ([posts.md](part2-posts/posts.md)).
- **Dana's "10 hours a month" line isn't used anywhere.** Her own brief says no time-saved study exists. The guardrail blocks it.

## What's where

| Part | Deliverable | Files |
|---|---|---|
| 1 | Research file: 19 linked observations, 14 in the audience's own words, in 4 themes | [part1-research/research.md](part1-research/research.md) |
| 1 | Topic slate: 7 scored topics, the starting-audience call, the batch, 4 topics we won't write | [part1-research/topic-slate.md](part1-research/topic-slate.md) |
| 1 | How the posts close: research on B2B calls to action, and the rule adopted | [part1-research/cta-research.md](part1-research/cta-research.md) |
| 2 | Five post drafts, A/B pair marked, with hypothesis, deciding metric and time to read | [part2-posts/posts.md](part2-posts/posts.md) (sources in [drafts/](part2-posts/drafts/); each post's first comment, with the asset given away openly, is in [assets/](part2-posts/assets/)) |
| 2 | 47-second video and its script | [part2-video/lp-letter.mp4](part2-video/lp-letter.mp4), [script.md](part2-video/script.md) |
| 3 | Automation: Claude Code project (subagents, skills, guardrail hook) plus Python tools and tests | [RUN.md](RUN.md), `tools/`, `.claude/`, `config/`, `tests/` |
| 4 | November readout: chart, tables and the note | [part4-readout/readout.md](part4-readout/readout.md), [chart.png](part4-readout/chart.png), [tables.md](part4-readout/tables.md) |
| | AI session logs | [ai-logs/README.md](ai-logs/README.md) |
| | What I directed, what was caught and fixed, and the dead ends | [process-log.md](process-log.md) |
| Bonus | X threads for two posts; a two-week test calendar | [bonus/](bonus/) |

## Not included in this public repo

The only material First Epic provided was the brief (a PDF) and a sample results CSV. Those
are **their** material, so they're kept out of this repository. A few files (`CLAUDE.md`,
`config/facts.json`, `tools/readout.py`) reference `fixtures/…` as their source of truth;
that input simply isn't published here. The screen-recording walkthrough is also omitted.

## How AI was used

Claude (Opus) led the work in one chat. It sent research to Sonnet agents (founder voices, small-fund voices, LinkedIn practice, the AI-writing ban list, scoring rubrics) and a Haiku agent that re-opened every research link and checked each quote. A separate reviewer agent graded the finished work against the rubric before submission. I made the open calls (starting audience, A/B variable, topics), asked for the fictional-name check, the ban list and the rubric research, directed the build of the automation, and reviewed the outputs. The full log is linked in [ai-logs/](ai-logs/), and [process-log.md](process-log.md) separates what I directed from what the AI and the tests caught.

## Design note

The brief includes no brand design guidelines (no logo, colours or typeface), so the video and the readout chart use a generic, neutral template: Inter type, an off-white background and one blue accent. With Brindlepost's real brand kit, only the colour and font constants at the top of `part2-video/make_video.py` and `tools/readout.py` would change.

## What I didn't reach

- No European founder or small-fund voices from 2024 to 2026; the batch assumes their concerns match the US ones.
- No LinkedIn comment threads in the research (the tools couldn't open LinkedIn).
- The A/B result needs four pairs and about twelve weeks to read (2 March), and with numbers this small it will still be directional.
- The video has no voiceover; it's built for sound-off viewing.
