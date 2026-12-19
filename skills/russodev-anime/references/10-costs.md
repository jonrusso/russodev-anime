# 10. Real costs, take by take

VERA vs NINA, 19/12/2026, read from the Higgsfield transactions list and confirmed with `higgsfield generate cost`. Credits, not money: the price of a credit depends on your plan.

## Planned against spent

The plan was quoted at 113.5 credits before any image: four sheets, six manga pages, two 480p drafts per act and three 1080p finals. After the first round the director opened the budget ("pode gastar a vontade, força total"), drafts went from two per act to four or five per act in every round, across five rounds, and the film ended at 533.5, 4.7 times the plan. Quote the plan, and quote again whenever a round is added.

## What was spent

| Item | Count | Unit price | Credits |
|---|---|---|---|
| Anime Studio sheets (2 style test, NINA, gym, rooftops) | 5 | 1.75 | 8.75 |
| Kling 4.5 drafts, 480p, 6 s | 9 | 6 | 54 |
| Kling 4.5 drafts, 480p, 7 s | 28 | 7 | 196 |
| 1080p finals made before the edit (none used) | 4 | 17.5 or 20 | 77.5 |
| 1080p finals of the five takes in the cut | 5 | 17.5 or 20 | 97.5 |
| Higgsfield AI reframe to 9:16 (dropped by the agent before the director saw it) | 1 | 99.75 | 99.75 |
| **Total** | | | **533.5** |

Draft rounds: act 1, 5 drafts of 6 s; then v02 (4 x 6 s, 4 x 7 s, 4 x 7 s), v03 (8 x 7 s), v04 (8 x 7 s) and v05 (4 x 7 s). 37 drafts, 250 credits.

## What the film needed

- **Waste:** the early 1080p finals, 77.5 credits (rule 7 avoids it). The reframe (99.75) was the right tool for the vertical; it was lost because the agent dropped it without showing it (rule 15).
- **Floor:** the five takes in the cut cost 34 credits as drafts (6 + 7 + 7 + 7 + 7) and 97.5 as finals; with the sheets, 140.25. No real film hits the floor, because you cannot know in advance which drafts will be the good ones.
- **A realistic first film** with one round of five drafts per act: 8.75 in sheets, 100 in drafts (5 x 6 s, 5 x 7 s, 5 x 7 s) and 97.5 in finals, about 206 credits, plus the vertical: 99.75 for an AI reframe of a 7.58 s take, or about 27 for a new 7 s generation in 9:16 (7 for the draft, 20 to finalize). Each extra round of an act adds 35.

## Prices seen on 19/12/2026

| Job | Credits |
|---|---|
| Anime Studio character or location sheet, 2K | 1.75 |
| Kling 4.5 Preview, 480p draft | 1 per second |
| Kling 4.5 Preview, finalize a 6 s draft to 1080p | 17.5 |
| Kling 4.5 Preview, finalize a 7 s draft to 1080p | 20 |
| Kling 4.5 Preview, straight to 1080p, 6 s / 7 s / 10 s (quote only) | 15 / 17.5 / 25 |
| Higgsfield AI reframe, 7.58 s to 9:16 1080p (quote confirmed in the CLI) | 99.75 |
| Kling 4.5 Preview, 480p draft in 9:16 | same as 16:9, 1 per second |
| Anime Studio video | not measured by us: quote it |

## Time

From the first sheet to the last 1080p: about two hours (15:10 to 17:17, Brasília time). The edit took 40 minutes of that.

## Before any paid job

Quote it (`estimate_video_cost` in the connector, `higgsfield generate cost` in the CLI), show the number, wait for a yes, write the job id in the manifest. If a job was already sent, poll it; never send it again.
