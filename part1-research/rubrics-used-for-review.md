# Rubrics for the Brindlepost growth-marketing challenge

Only pages I opened are cited. Where a criterion is my own adaptation (not from a source), it is marked "adapted".

## A. Scoring work samples / take-homes
Sources: [SHRM, interview rating scales](https://www.shrm.org/topics-tools/news/talent-acquisition/build-consistent-hiring-decisions-with-job-interview-rating-scal); [OPM, structured interviews](https://www.opm.gov/policy-data-oversight/assessment-and-selection/other-assessment-methods/structured-interviews/)
- Define the scale before reviewing and say what each number means (is a 3 acceptable or average?).
- Anchor each level in observable behaviours/outputs, with poor / acceptable / excellent examples per competency (SHRM). OPM: structured scoring uses benchmarks of proficiency and limits rater discretion.
- Halo (one strong trait inflates unrelated scores) and horns (the reverse) are named biases. Controls: score one criterion at a time across all candidates, judge against the job standard not against other candidates, require written evidence for each score, calibrate soon after.
- OPM: panel members score independently, then discuss large discrepancies. Used here: human score + automated score, reconcile gaps over 1 point.
- Caveat: OPM page does not discuss halo, and SHRM is a practitioner article, not a study.

## B. Prioritising topics
Sources: [Intercom on RICE](https://www.intercom.com/blog/ice-prioritization/); [Growth Method, ICE/RICE/PIE](https://www.growthmethod.com/prioritisation-frameworks/); [Sprout Social, prioritisation frameworks](https://sproutsocial.com/insights/prioritization-frameworks/)
- RICE = Reach, Impact, Confidence, Effort; Intercom's impact scale is 3/2/1/0.5/0.25 and confidence 100/80/50%. Formula Reach x Impact x Confidence / Effort is per Growth Method.
- ICE is fastest but subjective and ignores audience size; PIE (Potential, Importance, Ease; 1-5 each per Sprout) is built for single-page tests and is poor for multi-channel work.
- Sprout: define what "value" means before ranking; frameworks help strip out personal enthusiasm; confidence lowers rank of ideas with thin data.
- I found no published content-topic-specific scoring rubric. The criteria used below (audience evidence, buying intent, author credibility, differentiation) are ADAPTED from RICE's Confidence (= evidence) and Impact (= buying intent).
- Takeaway for grading: a candidate need not use a named framework, but must show an explicit, evidence-weighted ranking and reject topics with reasons.

## C. Judging B2B social posts
Sources: [Straight North, LinkedIn posts that generate leads](https://www.straightnorth.com/blog/how-to-write-linkedin-posts-that-generate-leads/); [Exit Five newsletter #190](https://exitfive.com/newsletter/the-secret-to-a-great-linkedin-post-exit-five-newsletter/)
- Straight North: hook in the first one or two lines; claims backed by numbers/timeframes; open with a problem the reader recognises; first-person voice; low-pressure CTA; short paragraphs; judge by decision-maker engagement, not likes.
- Exit Five: very short hook, concrete over vague, personal story over lecturing, minimal extras (link in comment), test openers.
- Both are practitioner opinion, not validated rubrics; no formal published scorecard was found. Rubric below converts their advice into binary checks, plus a "generic AI output" check (adapted).

## D. Judging an experiment plan
Sources: [GrowthBook, 7 steps to better experiment design](https://dev.to/growthbook/7-steps-to-better-experiment-design-5fnf); [Optimizely, basic experiment plan](https://docs.optimizely.com/experimentation-strategy/docs/create-a-basic-experiment-plan)
- GrowthBook: specific testable hypothesis tied to a goal; ONE primary metric (plus secondary and guardrail); plan duration in advance from MDE, variance and traffic; do not stop when a metric looks good; check baselines.
- Optimizely: plan lists hypothesis, audience, what each variation changes, primary/secondary metrics, significance thresholds, owners and deadlines. It does not give a hypothesis format or sample-size method.
- Adaptation for LinkedIn: a single founder's feed has tiny n, so the honest test is a directional read with a stated threshold, not significance. Credit candidates who say so (adapted).

## E. LLM-as-judge / evals
Sources: [Autorubric (arXiv 2603.00077)](https://arxiv.org/html/2603.00077); [Hamel Husain, LLM judge](https://hamel.dev/blog/posts/llm-judge/)
- Autorubric: binary MET/UNMET had the highest exact accuracy in its test; ordinal scales need bounded levels with behavioural anchors, and LLM judges had low exact but high adjacent agreement; one LLM call per criterion reduces criterion conflation and halo; every verdict gets an explanation; allow CANNOT_ASSESS; mitigations are model-dependent.
- Hamel: prefer pass/fail over 1-5 (3 vs 4 is not actionable); critique before verdict; one domain expert's labels define truth; calibrate on labelled examples, report true positive/negative rates; recalibrate when the model changes.
- Design decisions: binary checks wherever possible; 1-3 scale only where gradation matters; automated judge scores one criterion per call, critique first; a human spot-checks (see Use below).

## Use
1. Score each criterion independently, deliverable by deliverable, evidence quote/timestamp required.
2. Automated judge: binary criteria only (B-marked), one call per criterion, critique then verdict, CANNOT_ASSESS allowed (video, screen recording need transcript). Humans score the 1-3 criteria and read any binary fail.
3. Calibrate on 3-5 hand-scored sample submissions before the first real one.
4. Weights: open-calls ownership and honesty are scored as cross-cutting criteria (X1, X2) so they are not smeared into a halo.

Legend: B = binary pass/fail. S = anchored 1-3 (1 weak, 2 acceptable, 3 strong). Judging point abbreviations: GRD grounded topics, AUD starting-audience call and rejects, POST stop-worthy posts, TEST readable test, VID one idea, AUTO runs from own files with guardrail, DIAG diagnosis from numbers, OWN made open calls, HON honest dead ends.

# Rubric by deliverable

## 1. Audience research file (GRD)
| ID | Type | Test |
|---|---|---|
| 1.1 | B | At least 15 observations, each with a working link to a real public source (post, comment, thread), not a homepage. |
| 1.2 | B | Every observation is tagged to a theme and each theme has 3 or more observations. |
| 1.3 | B | Observations are the audience's own words or behaviour (founders/fund partners), not vendor or influencer opinion. Spot-check 5 links. |
| 1.4 | S | Coverage of both audiences. 1: one audience only. 2: both, unevenly. 3: both, with a note on where they differ. |
| 1.5 | S | Insight. 1: lists quotes. 2: themes named. 3: themes state a tension or unmet need relevant to investor updates. |

## 2. Topic slate (GRD, AUD, OWN)
| ID | Type | Test |
|---|---|---|
| 2.1 | B | 5-7 topics; each cites at least one observation from file 1 by ID. |
| 2.2 | B | Each topic states audience, angle, and why it leads to a qualified conversation (not impressions). |
| 2.3 | B | A single starting audience (funds OR founders) is chosen, with at least two reasons and one stated trade-off. "Both" fails. |
| 2.4 | B | At least 3 rejected topics, each with a specific reason tied to evidence, credibility or differentiation. |
| 2.5 | S | Ranking logic. 1: unranked list. 2: ranked with a stated rule. 3: scored on evidence, buying intent, author credibility, differentiation (adapted RICE/ICE), with confidence flagged. |
| 2.6 | B | Candidate states at least one judgement call made without being told (OWN). |

## 3. Five LinkedIn drafts (POST, TEST, OWN)
| ID | Type | Test |
|---|---|---|
| 3.1 | B | Each post's first two lines name a specific situation, number or claim; no generic opener ("In today's fast-paced world"). |
| 3.2 | B | Each post has at least one concrete detail (number, example, named artefact) a reader could check or picture. |
| 3.3 | B | No spelling/grammar errors, no filler transitions, consistent voice across the five; reads like one person. |
| 3.4 | B | CTA is low-pressure and aimed at a conversation (comment/DM), not "book a demo". |
| 3.5 | B | Passes a "generic AI" check: removing the company name would still leave something only this founder could say. Judge critique required. |
| 3.6 | S | Stop-worthiness for a busy fund partner/founder. 1: skim past. 2: mildly useful. 3: would reply or save. Score on the post the reviewer likes least, to limit halo. |
| 3.7 | B | One A/B pair exists: same topic, ONE difference, hypothesis, deciding metric, and time to read (see 3.8-3.10). |
| 3.8 | B | Hypothesis is falsifiable ("If X then Y because Z"). |
| 3.9 | B | Deciding metric is tied to qualified conversations (e.g. qualified DMs/replies from target ICP), not likes/impressions; secondary metrics may be listed. |
| 3.10 | S | Time to read. 1: none or "a week" unexplained. 2: stated period. 3: period justified against realistic volume, with a stated threshold and a note that n is small so the read is directional. |

## 4. 30-60 second video + script (VID)
| ID | Type | Test |
|---|---|---|
| 4.1 | B | Duration 30-60 s. |
| 4.2 | B | One idea: the one-sentence summary written by the reviewer matches the candidate's stated idea. |
| 4.3 | B | A concrete hook within the first 5 seconds. |
| 4.4 | B | Script and delivered video match (no major drift); on-screen text/captions legible. |
| 4.5 | S | Clarity. 1: two or more ideas or jargon. 2: clear but flat. 3: clear, specific, ends on a single next step. |

## 5. AI automation with guardrail (AUTO)
| ID | Type | Test |
|---|---|---|
| 5.1 | B | Runs end-to-end from its own files (README or one command) on a clean checkout; reviewer reproduces it. |
| 5.2 | B | No hard-coded secrets; inputs and outputs are in the repo. |
| 5.3 | B | Guardrail exists in code or config AND a test/example shows it firing (blocks or flags a bad output). |
| 5.4 | B | Automation serves a task in the challenge (e.g. research triage, draft check), and the candidate states what a human still does. |
| 5.5 | S | Guardrail quality. 1: cosmetic or prompt-only. 2: rule-based check. 3: checks a failure that matters here (invented stats, fabricated quotes, voice drift) plus a log of failures. |

## 6. Data readout, 12 posts (DIAG, HON)
| ID | Type | Test |
|---|---|---|
| 6.1 | B | Every claim cites a number from the provided data; no claim without one. |
| 6.2 | B | Names a primary diagnosis (not a list of 6 possible causes) and ranks alternatives. |
| 6.3 | B | Compares posts to each other (e.g. topic, format, audience, hook) and shows which variable separates higher from lower. |
| 6.4 | B | States what the data cannot show (n=12, confounds, no qualified-conversation data) rather than overclaiming. |
| 6.5 | S | Actionability. 1: generic advice. 2: advice follows from diagnosis. 3: next-month changes mapped to the test in deliverable 3. |

## 7. 10-15 min screen recording (OWN, HON)
| ID | Type | Test |
|---|---|---|
| 7.1 | B | Length 10-15 minutes and walks through deliverables 1-6 in order. |
| 7.2 | B | Names at least three open calls the candidate made and why (OWN). |
| 7.3 | B | Reports at least one dead end, failed attempt or thing that did not work, specifically (HON). Zero dead ends fails. |
| 7.4 | B | Statements match the artefacts (spot-check 3 claims against files). |
| 7.5 | S | Reasoning. 1: narrates what was done. 2: explains why. 3: explains why, alternatives rejected, and what they would do next with more data. |

## Cross-cutting (apply once, after deliverable scores)
| ID | Type | Test |
|---|---|---|
| X1 | S | Ownership. 1: waited for or copied instructions. 2: made some calls. 3: made the open calls and defended them (2.3, 2.4, 7.2). |
| X2 | S | Honesty. 1: success-only narrative or claims that fail spot checks. 2: some limits stated. 3: dead ends, failures and uncertainty reported plainly (6.4, 7.3). |
| X3 | B | Excellent English across all written pieces: reviewer finds no errors in a 300-word sample from each of deliverables 2, 3 and 6. |

Suggested scoring: binary = 1 point each; S criteria = 0/1/2 (score minus 1) doubled in weight for 2.3, 3.6, 3.9, 6.2, X1, X2. Hard gates: fail 2.3, 3.9 or 5.3 flags the submission for human review regardless of total.
