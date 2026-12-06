---
name: readout
description: Rebuild the monthly results tables and chart from a LinkedIn results CSV and write a diagnosis drawn only from those numbers. Use when a new month's results file arrives or the November readout needs re-running.
argument-hint: [path to results CSV; defaults to fixtures/FIXTURE-polaris-last-batch.csv]
---

# Monthly readout

Arguments: $ARGUMENTS

1. Run `python tools/readout.py $ARGUMENTS`. It writes `part4-readout/tables.md` and `part4-readout/chart.png` (the chart needs matplotlib; the tables don't).
2. Read `part4-readout/tables.md`. Every claim you write must cite a number from it. If you can't point to the number, drop the claim.
3. Write or update the note in `part4-readout/readout.md`:
   - one primary diagnosis, then the alternatives ranked;
   - what the data can't show (sample size, confounds, no qualified-conversation data);
   - what to change, each change mapped to where it shows up in the drafts in `part2-posts/drafts/`.
4. Keep it under 700 words, in plain English, with no AI tells from `config/banlist.json`.
