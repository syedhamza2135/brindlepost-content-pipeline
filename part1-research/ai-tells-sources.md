# AI tells ban list for LinkedIn drafts

Machine version: `ai-tells.json` (same folder). HARD = block, SOFT = warn.

Source note: Wikipedia:Signs of AI writing returned "url_not_found" on every fetch, so it was NOT read directly and is not cited. Its content is represented only through articles that summarise it (TechCrunch, Beutler Ink, FlowingData, Lit Hub, Be Spacific, Decrypt). Claims about curly quotes and title case are not confirmed by any page I opened; they are included as standard heuristics (marked "unverified").

Sources opened:
- Kobak et al., excess vocabulary study: https://arxiv.org/html/2406.07016v5
- Why does ChatGPT "delve" so much: https://arxiv.org/html/2412.11385v1
- 500 AI LinkedIn posts analysis (author calls it directional): https://dev.to/adrianvegaresearch/i-analyzed-500-ai-generated-linkedin-posts-heres-what-they-all-have-in-common-2h36
- LinkedIn slop critique: https://www.trevorlasn.com/blog/linkedin-is-drowning-in-ai-generated-content-slop
- Generic posts need a point: https://hackernoon.com/your-ai-written-linkedin-posts-need-a-point-not-polish
- TechCrunch on the Wikipedia guide: https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia/
- Beutler Ink summary of the guide: https://www.beutlerink.com/blog/how-to-spot-ai-writing
- FlowingData: https://flowingdata.com/2025/10/20/signs-of-ai-writing-on-wikipedia/
- Lit Hub: https://lithub.com/heres-a-handy-guide-to-help-you-spot-ai-writing/
- Decrypt, 5 biggest tells: https://decrypt.co/348923/5-biggest-tells-something-written-ai
- Entrepreneur on LinkedIn and AI slop: https://www.entrepreneur.com/business-news/linkedin-is-fighting-back-against-ai-slop-and-ai-comments
- Be Spacific: https://www.bespacific.com/?p=117756

Caveat from the sources: no single tell proves AI. The Wikipedia guide is described as signs of possible problems, not a ban, and em dashes alone mean little. The real failure is generic content with nothing specific. Hence the severity split and thresholds.

## 1. Words

HARD (block). Nobody writing about cash, runway or close processes needs these.
- delve / delves / delved / delving: top excess word in the 2024 study (ratio about 28). https://arxiv.org/html/2406.07016v5
- underscore(s/d/ing), showcasing, intricate / intricacies, groundbreaking, realm, garnered, commendable: in the study's focal-word lists. https://arxiv.org/html/2412.11385v1
- tapestry, pivotal, multifaceted, plethora, myriad, meticulous(ly), embark, beacon, treasure trove: named in the Wikipedia-guide summaries or standard slop vocabulary. https://www.beutlerink.com/blog/how-to-spot-ai-writing
- seamless(ly), game-changer / game-changing, unleash, supercharge, revolutionize, synergy, holistic, cutting-edge, ever-evolving, paradigm shift: hype words; "game-changer" appeared at 19x normal frequency in the LinkedIn sample. https://dev.to/adrianvegaresearch/i-analyzed-500-ai-generated-linkedin-posts-heres-what-they-all-have-in-common-2h36 and https://hackernoon.com/your-ai-written-linkedin-posts-need-a-point-not-polish
- moreover, furthermore: stiff connectives no operator uses in a post.

SOFT (warn; legitimate in some contexts).
- leverage (operating or financial leverage is real), landscape, robust, crucial, foster, elevate, unlock, navigate, empower, streamline, harness, enhance: safe-vocabulary verbs. https://decrypt.co/348923/5-biggest-tells-something-written-ai
- comprehensive, notably, vital, paramount, poised, nuanced, transformative, impactful, innovative, innovation, disruptive: generic positives. https://arxiv.org/html/2406.07016v5
- ecosystem, dynamic, insights, actionable, journey, deep dive, best practices, thought leader/leadership, game plan: abstract nouns. https://hackernoon.com/your-ai-written-linkedin-posts-need-a-point-not-polish
- testament, showcase, align(s), curated, bolster, resonate, pave the way, vibrant: ornamental verbs and nouns.
- ultimately, essentially, honestly, genuinely, incredibly, truly: intensifiers and wrap-up adverbs.

## 2. Phrases

HARD (30 regexes in JSON). Groups:
- Scene-setting openers: "In today's fast-paced world", "in the ever-evolving". Generic scene-setting is a named tell. https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia/
- Permission words: "Here's the thing" (34x normal rate), "Let that sink in" (28x), "Read that again" (22x). https://dev.to/adrianvegaresearch/i-analyzed-500-ai-generated-linkedin-posts-heres-what-they-all-have-in-common-2h36
- Filler: "It's worth noting", "It's important to remember", "At the end of the day", "plays a crucial role", "a testament to", "Let's dive in", "Buckle up", "take it to the next level".
- Announcement openers: "I'm thrilled/humbled/delighted/excited to announce/share". The stock LinkedIn opener.
- Engagement-bait closers: bare "Agree?", "Thoughts?", "What do you think? Let me know in the comments", "Comment YES if...", "Repost if...", "Follow me for more", "Tag someone who needs to hear this". https://hackernoon.com/your-ai-written-linkedin-posts-need-a-point-not-polish and https://www.trevorlasn.com/blog/linkedin-is-drowning-in-ai-generated-content-slop
- "Here's what nobody tells you...": humble-brag confession opener (27% of the sample).
- Assistant leakage: "As an AI", "Great question!", "Certainly!", "I hope this helps". Leftover chatbot replies are a named tell. https://lithub.com/heres-a-handy-guide-to-help-you-spot-ai-writing/

SOFT (24 regexes): "And honestly?", "Full stop.", "The truth is", "To be honest/clear", "Key takeaways", "In conclusion/summary", "Whether you're a X or a Y,", "stay ahead of the curve", "move the needle", "when it comes to", "in a world where", "more than ever", "changed everything", "I used to think... until", "unpopular opinion / hot take", "While X is true, Y" (balanced-clause hedging, https://decrypt.co/348923/5-biggest-tells-something-written-ai).

## 3. Structures (detection rules are in the JSON)

1. Negative parallelism, "It's not X, it's Y" (17x in the sample), "not just X but Y", "less about X and more about Y". Top structural tell. https://www.beutlerink.com/blog/how-to-spot-ai-writing and https://decrypt.co/348923/5-biggest-tells-something-written-ai. Regex; block on 2+.
2. Rule of three: default triplets. Regex on suffix-matched adjective/noun triplets plus a count of generic "A, B, and C" lists; warn at 3 per short post.
3. Rhetorical-question hook. Regex on first line ending in "?". Warn.
4. Setup-reveal beats: "Here's why:", "The result?", "The catch:". Regex; block on 2+.
5. Self-answered question: "Why? Because...". Regex. Warn.
6. Colon or em-dash reveal. Regex plus count; warn at 3+.
7. Stack of one-sentence paragraphs: 91% of the AI-sample posts. Heuristic: 6+ paragraphs and 70%+ single-sentence warns, 85%+ blocks. https://dev.to/adrianvegaresearch/i-analyzed-500-ai-generated-linkedin-posts-heres-what-they-all-have-in-common-2h36
8. Staccato fragments: three or more very short sentences in a row. Regex.
9. Bolded inline headers in bullets, and unicode bold. Regex; "Term: Definition" bullets are a named formatting tell. https://www.beutlerink.com/blog/how-to-spot-ai-writing
10. Emoji bullets and arrows. Regex; block at 2+ lines.
11. Hashtag wall. Regex for 4+ hashtags in a row.
12. Numbered "7 lessons" listicle (34% of the sample, generic lists called out). Regex on first line; warn.
13. Generic or restating conclusion: "Overall", "In conclusion" are a named tell. Regex plus first/last paragraph word-overlap check (Jaccard 0.5).
14. Engagement-bait final question. Regex plus short-last-line heuristic.
15. Hedging stack. Regex plus hedge-word density (more than 3 per 100 words).
16. False humility and invented vulnerability ("I was broke. Then...", "I don't have all the answers"). The "fake-sounding story" tell. https://www.trevorlasn.com/blog/linkedin-is-drowning-in-ai-generated-content-slop. Warn only; a real story with figures and dates should pass.
17. Contrarian hook ("Most founders think X. They're wrong."), 38% of the sample openers. Regex.
18. False range ("From X to Y, from..."). https://www.beutlerink.com/blog/how-to-spot-ai-writing
19. Trailing participle importance clause (", underscoring its importance"). https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia/
20. Uniform sentence rhythm. Heuristic: sentence-length stdev under 4 across 8+ sentences. https://decrypt.co/348923/5-biggest-tells-something-written-ai

## 4. Punctuation and formatting

- Em dashes: LLMs use more than casual human writers, in place of commas, colons or parentheses. https://flowingdata.com/2025/10/20/signs-of-ai-writing-on-wikipedia/ Not proof on its own. Rule: warn at 1 per 100 words; block at 4+ in a post.
- Curly quotes and apostrophes (unverified: not confirmed in sources I opened): warn on any; block when mixed with straight quotes.
- Title Case headers (unverified): heuristic in JSON.
- Excess bold: named tell. https://www.bespacific.com/?p=117756
- Emoji density and emoji in headers: named formatting tell. https://www.beutlerink.com/blog/how-to-spot-ai-writing Warn at 2, block at 4+.

## Notes for the linter
- Word lists include inflections; match with word boundaries, case-insensitive.
- Structure regexes using `\A`, `\Z` or `^` expect the full post text; use `re.M` where the pattern begins with `(?m)` or contains `^`.
- Regexes were checked against a plain operator-voice sample (no false positives) and a slop sample (12 patterns hit).
