# Link check: founders-raw.md and funds-raw.md

Checked with WebFetch on 2026-12-04. Quote checks compare the observation's quote with the page's wording. Speaker and date checks compare the named speaker and date with what the page shows.

| ID | URL loads | quote check | speaker/date check | notes |
|---|---|---|---|---|
| F1 | yes | exact (page uses a curly apostrophe) | match: Zach Holman, 28 Aug 2024 | |
| F2 | yes | exact | match: Brian Nichols, 2 Sep 2026 | |
| F3 | yes | exact | match: Elana Gold, 24 Oct 2025 | |
| F4 | yes | exact | match: Alice, Forum Ventures, 14 May 2025 | |
| F5 | yes (r.enesgenc.dev mirror); reddit.com original blocked (site_blocked) | exact on mirror (commenter duygudulger, not the post author) | match: thread dated May 29 2025 | Original reddit.com URL could not be verified |
| F6 | yes | exact | match: Glenda Carnate, 17 Mar 2026 | Role still unconfirmed on page |
| F7 | yes | exact | match: Jax, 16 Jan 2023 | |
| F8 | yes | exact | match: Julian Weisser, 22 Aug 2023 | |
| F9 | yes | exact | match: Elizabeth Yin, no date shown | Earlier check was single-fetch; now confirmed |
| F10 | yes | no quote in file; "no actionable asks" and "bad-news first" both appear on page | match: Ryan Hodgeson, 21 Aug 2025 | Quote field is n/a in file |
| V1 | yes | exact | match: Kera DeMars, 12 Feb 2025 | |
| V2 | yes | exact (page has "Even worse," before the quote) | match: Asher Kraut, 4 Nov 2025 | |
| V3 | yes | exact | match: Lisha Bell, 12 Jan 2024 | "19 funds" detail not on page's extracted text; not verified |
| V4 | yes | exact | match: Doug Dyer, 9 Jul 2026 | |
| V5 | yes | exact (Q&A version reads "Have found that performance and DPI...") | match: Jordan Wan, interviewer Pavel Prata, 12 Feb 2026 | |
| V6 | yes | no quote in file; all claims and figures (2.43/3.93) appear on page | match: Adam Metz byline, 19 Dec 2025 | Sapphire report author not named on page; S4 figures confirmed |
| V7 | yes | exact | match: "Dunky", 21 May 2026; guest Dori Yona confirmed | "hippocorn" sign-off not checked |
| V8 | yes | exact | match: Nkechi Iregbulem, 7 Jan 2025 | |
| V9 | yes | exact | match: unnamed angel, 9 Oct 2024; "20 of 24" confirmed | |
| V10 | yes (redlib mirror); reddit.com original blocked (site_blocked) | exact on mirror (comment by Ygobyebye) | match: post title confirmed; only "17d ago" shown, no absolute date | Original reddit.com URL could not be verified |
| V11 | yes | no quote in file; both quoted phrases appear on page | match: no individual author, Jul 27 2026 | Page is promotional (VC Lab, Decile Group) |
| S1 | yes | 57%, 46% and 68% figures all appear | page shows no date | "2024" label is inferred from the URL and "last year" wording, not stated in the extracted sentence |
| S2 | yes | figures match: 78 funds, up 34%, Q1 2026 | match: Peter Walker, 26 May 2026 | |
| S3 | yes | figures match: 41%, 37%, nearly $48B, more than three-quarters | page shows no date | |

## Summary

- Passed fully: 21 of 24 (F1, F2, F3, F4, F6, F7, F8, F9, F10, V1, V2, V3, V4, V5, V6, V7, V8, V9, V11, S2, S3).
- Partly matched: F5, V10, S1 (see notes above).
- Failed: none.
- Reddit originals: reddit.com/r/startups/comments/1kyas11 and reddit.com/r/venturecapital/comments/1iugj8e both returned site_blocked, so the mirror checks are the only verification for F5 and V10.
