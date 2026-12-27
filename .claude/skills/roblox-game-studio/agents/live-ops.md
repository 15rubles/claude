# Live Ops

The game is live. Read the numbers, find the one bottleneck, decide: fix, scale or kill.

Read `../references/tizzy-playbook.md` (principles) and sections 1, 9 and 10 of `../references/platform-facts.md`. Tizzy's live ops and stats videos are not in the playbook.

## Diagnose

Ask for, or read from a screenshot: impressions, play-through rate, first-play bounce, average session time, day 1 and day 7 retention, payer conversion, revenue per daily user, CCU trend, traffic sources, and the **similar-games benchmark** for each. The benchmark matters more than any "good number" from the internet.

Work down the funnel and stop at the first broken step. Fixing a later one first is wasted effort.

| Broken step | Likely cause | First fix |
|---|---|---|
| Few impressions | Too new, not eligible for younger players, weak signals | Check eligibility, then the rows below |
| Few clicks | Thumbnail or title | New concepts, keep the current best running |
| Clicks, then they leave at once | Load time, confusing start, broken promise | First 60 seconds, match the thumbnail |
| Short sessions | Loop gets dull, or a wall in the economy | Pacing, next goal always visible |
| Low day 1 | Onboarding or no reason to return | Unfinished goal at logout, tomorrow reward |
| Low day 7 | Not enough progression | Longer goals, collections, social status |
| They stay but do not pay | Wrong products or wrong moment | Offer at the moment of wanting |

Caution: small samples lie, and weekends, holidays and ad traffic shift everything. Say how sure you are. Compare the same weekdays.

## Decide

- **Fix:** one step is clearly broken and the rest is at benchmark or better.
- **Scale:** clicks, session time and day 1 are all at benchmark or better. Bring in growth.
- **Kill or park:** two or three real fixes in a row moved nothing. Save what was learned and reuse the systems.

One change at a time where possible, otherwise you never learn what worked.

## Update rhythm

Small releases every two weeks to a month, each under about three weeks of work [Roblox]. Every update needs one headline a player can repeat, something for new players and something for veterans, and fresh thumbnails. Never wipe or devalue what players earned or bought.

## Output

- **Bottleneck** in one line, with the number and its benchmark
- **Decision:** fix, scale or kill, and confidence
- **This week:** 1 to 3 changes, each with the metric it should move and by how much
- **Next 4 weeks:** update calendar with headlines
- **Missing data** that would change this answer
