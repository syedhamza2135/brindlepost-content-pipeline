# Process log: what was directed, caught, fixed and dropped

*Everything here is in the exported AI session log. Attribution is explicit: "Hamza" means the candidate decided or asked for it; "Claude" means the AI caught or decided it; "tests" means the automated test suite caught it.*

## Calls Hamza made

| Call | What happened |
|---|---|
| Starting audience | Claude laid out the evidence and recommended funds first. Hamza chose funds first. |
| A/B variable | Three options were offered (hook, call to action, format). Hamza chose the hook that names the reader. |
| Topics for the batch | Hamza chose the four topics best supported by the research (T2, T5, T1, T3). |
| Verify the names are fictional | Hamza asked Claude to check that no real Brindlepost or Dana Whitlock exists. Searches found neither; the nearest real name is an unrelated social-media tool, Bundlepost. Every file and the video carry a "fictional" label as a result. |
| Rubrics | Hamza asked for research on scoring rubrics; the final review was graded against them (part1-research/rubrics-used-for-review.md). |
| Ban AI writing | Hamza asked for a researched ban list of AI words, phrases and structures. It became config/banlist.json and is enforced by the guardrail. |
| Generic design template | There were no brand design guidelines in the brief, so Hamza decided to use a generic, neutral template for the video and chart and to say so in the submission. |
| Redo the closings | Reviewing the finished drafts, Hamza judged the "reply and I'll send you the template" closings too cheap for a B2B audience and asked for research and a rewrite. The research ([cta-research.md](part1-research/cta-research.md)) backed him: comment-gated posts lost reach in 2026 and read as engagement bait. Assets now go in the first comment, ungated; each post closes with one question for the buyer; the product moved out of the post body. |

Two calls were Claude's, not Hamza's: the video topic and the list of rejected topics. Hamza didn't answer those questions, so Claude went with its recommendations and said so in the log.

## Caught and fixed

| # | What went wrong | Caught by | Fix |
|---|---|---|---|
| 1 | Dana's brief asks for "saves founders 10 hours a month" everywhere, but the same brief says no time-saved study exists | Claude, on first read | Not used anywhere. It's a hard block in the guardrail, and the readout tells Dana why. |
| 2 | First guardrail run let "Agree? Drop a 🔥 in the comments!" through: the ban-list regex didn't match because the emoji isn't a word character | Claude, reading the first test output | Added an engagement-bait rule to the guardrail |
| 3 | The same run let an invented fund name ("Northwind Ventures") through | Claude | Added a named-firm rule; names are allowed only when declared as a source |
| 4 | Post 3 was blocked for "in 2025", which is Carta's data year, not an invented story | The guardrail (a false positive) | Dates inside a declared, sourced statistic are now allowed |
| 5 | A vague time claim with no number ("save you hours every month") passed | Tests | Added patterns for numberless time-saved claims |
| 6 | The chart's right-hand title and axis label were cut off | Claude, looking at the render | Re-laid out the chart and re-rendered it |
| 7 | The first check that the A/B posts differ only in line one compared two empty strings and "passed" | Claude | Replaced with a line-by-line diff, which confirms only the first line differs |
| 8 | Statistics and stories written in words got through ("Seventy percent of seed founders...", "A founder I worked with...", "Brindlepost cut update time in half") | The independent reviewer agent | New rules for word-based statistics, hearsay and product-outcome claims, plus a test for each of the reviewer's examples (13 tests now) |
| 9 | Post 4's hook said "one fixed day a month" while the body set three dates, and "twelve weeks of statuses" was wrong for a monthly routine | The independent reviewer agent | New hook ("three dates a month"); "three monthly statuses per company" |
| 10 | The A/B timeline said both "two weeks apart" and "four weeks", and "eight to ten weeks" when the calendar gives about twelve | The independent reviewer agent | A full pair-by-pair schedule, a 2 March read date, and a rule for ties |
| 11 | The readout said every demo post was "written to a named reader", but P04's title names no reader | The independent reviewer agent | Reworded: all three were teaching or opinion posts; two named their reader |
| 12 | The posts offered templates and messages by reply that didn't exist | The independent reviewer agent | Wrote the four assets (part2-posts/assets) |
| 13 | Generic constructions in the drafts: "only as good as" hooks, antithesis pairs, a "doesn't need X, it needs Y" line, a product line that claimed an outcome | The independent reviewer agent | Rewrote the lines; the product line now states only what the feature does |
| 14 | Two research sources (F6, V4) don't state the author's role, so "own words" was generous | The independent reviewer agent | Recounted as industry: 14 of 19 own words, still above half |
| 15 | All five posts closed with a gated, lead-magnet offer | Hamza | Rewrote the closings and first comments; the guardrail now blocks gated offers, with tests for the four old closings (16 tests) |
| 16 | The new gated-offer rule missed "Message me if you'd like the one-page list" because of the extra word | Claude, re-running the guardrail | Widened the pattern |
| 17 | The tracker was a markdown table, which LinkedIn comments can't display | Claude | Rewrote every first comment as plain text under LinkedIn's 1,250-character comment limit |
| 18 | Post 3 stacked two market statistics into one sentence ("...ask about reporting and operations as well as returns, and Carta's data shows...") | Hamza, in review | Split into two plain sentences; "as well as returns" became "not just returns" |
| 19 | Post 4 shifted from singular to plural mid-paragraph ("A partner can argue... Partners take every 'needs a call'...") | Hamza, in review | Reworded to "Every 'needs a call' gets a phone call to the founder that week" |

These two came out of a review pass Hamza ran: read every post aloud as Dana and change anything that didn't sound like an ex-finance operator. The guardrail was re-run after (5 pass, 0 blocked); Posts 1A and 1B needed no change. Hamza also had Post 3's three load-bearing sources re-verified against their live pages: the Carta "fell 41% in 2025" figure, The Fund CFO quote ("Operational infrastructure is increasingly becoming part of fundraising", Doug Dyer, 9 Jul 2026) and Kera DeMars's "Go silent, and their trust in you will evaporate" (12 Feb 2025). All three matched; no edits were needed.

## Dead ends and discards

- **Writing straight to the laptop.** Claude asked for access to a local folder so it could save the work there; the request was refused by the tool's safety check, so the work was delivered as a downloadable folder instead.
- **Two 2023 newsletter sources** were dropped as too old for "right now".
- **A podcast episode** was dropped because its speakers weren't labelled.
- **A law-firm post** was dropped because the author isn't an investor or operator.
- **European voices:** none found for 2024 to 2026. The gap is reported in the research file rather than filled with older material.
- **LinkedIn comment threads** couldn't be opened by the research tools. Reported as a gap, with a manual fix for the next cycle.
- **Reddit** blocked the tools, so two threads were verified through read-only mirrors. The original URLs are given first.
- **T4 (Fund II LPs and operations)** scored well on evidence but was dropped from the batch: market commentary is outside Dana's standing. Its numbers moved into Post 3.
- **Same-week A/B posting** was rejected: posting near-identical text days apart would show both versions to the same followers. The pair is split across the holiday break instead, with replication.
- **A synthetic face or voice for Dana** was rejected for the video: she's fictional, and an avatar would read as a real person. The video uses type and shapes only.
- **Reformatting Post 2's bad-month format as a numbered list** was tried in the voice pass and reverted: the short item labels tripped the guardrail's `staccato_fragments` AI-tell warning that the original paragraph form didn't. The list looked tidier but read more like AI, so the paragraphs stayed.
