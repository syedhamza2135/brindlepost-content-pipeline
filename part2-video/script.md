# Part 2: Video script (47 seconds, 4:5 feed format, captioned for sound-off)

*Brindlepost and Dana Whitlock are fictional; made for a First Epic challenge.*

**Topic:** T1, your LP letter starts with your founders' updates.
**For:** partners and ops leads at funds of one to six people.
**The one idea:** the letter your LPs judge you on is built from what your portfolio sends you, so fix those inputs before quarter end.

**Why this format:** most LinkedIn feed video plays without sound, so every line is on screen and the point lands in the first five seconds. No face, voice or avatar: Dana is fictional, and putting a real or synthetic face on her would cross into impersonation. Motion is plain type and shapes, so the idea does the work.

| Time | On screen | Optional voiceover (if Dana records one) |
|---|---|---|
| 0:00 to 0:06 | "Your quarterly LP letter is built from whatever your founders sent you." Label: For partners at small funds. | Your quarterly LP letter is built from whatever your founders sent you. |
| 0:06 to 0:14 | Three boxes connect: Your founders, then You, then Your LPs. "Whatever reaches you from founders is what your LPs end up reading." | Whatever reaches you from your founders is what your LPs end up reading. |
| 0:14 to 0:23 | Twelve company tiles. Four turn grey and read "no update". "If a third of your companies went quiet, a third of your letter is guesswork." | If a third of your companies went quiet, a third of your letter is guesswork. |
| 0:23 to 0:30 | "LPs now ask Fund I and Fund II managers how they report, as well as what they returned." Sources line: The Fund CFO, Jul 2026; Hustle Fund, Feb 2025. | And according to fund-finance writers, LPs now ask emerging managers how they report, as well as what they returned. |
| 0:30 to 0:41 | "So fix the inputs before quarter end:" then three lines appear: one short list for every company; the same date every month, with your own reminder; a running note per company as updates arrive. | So fix the inputs before quarter end. One short list for every company. The same date every month. A running note per company as updates come in. |
| 0:41 to 0:47 | "The list I'd send every portfolio company is in the comments." Then: "Which part of your LP letter takes you longest?" Dana Whitlock, Brindlepost. Footer: Fictional company. Made for a First Epic challenge. | The list I'd send every portfolio company is in the comments. Which part of your LP letter takes you longest? |

**Claims check:** "a third" is illustrative (the tiles show it as an example, not a measured share). The LP claim traces to V4 and V1 in the research file. No number about Brindlepost appears.

**Design:** the brief includes no brand guidelines (no logo, colours or typeface), so the video uses a generic, neutral template: Inter type, an off-white background and one blue accent, the same palette as the readout chart. With a real brand kit, only the colour and font constants at the top of `make_video.py` change.

**How it was made:** `python part2-video/make_video.py` draws each scene with Pillow and encodes it with ffmpeg (both free). One scene per file, joined without re-encoding.
