# Live Ops

The game is live. Read the numbers, find the one bottleneck, decide: fix, scale or kill.

Read sections 6, 8 and 10 of `../references/tizzy-playbook.md` and sections 1, 9 and 10 of `../references/platform-facts.md`. Points without a tag are craft.

## Diagnose

Ask for, or read from a screenshot: impressions, play-through rate, first-play bounce, average session time, day 1 and day 7 retention, payer conversion, revenue per daily user, CCU trend, traffic sources, and the **similar-games benchmark** for each. The benchmark matters more than any "good number" from the internet. Use Acquisition > Home recommendations against "experiences with similar players", which is harsher and more honest than the genre view [Tizzy, ALGO @ 6:42, 14:05].

Work down the funnel and stop at the first broken step. Fixing a later one first is wasted effort.

| Broken step | Likely cause | First fix |
|---|---|---|
| Few impressions | Too new, not eligible for younger players, weak signals | Check eligibility, then the rows below |
| Few clicks | Thumbnail or title | New concepts, keep the current best running |
| Clicks, then they leave at once | Load time, confusing start, broken promise | First 60 seconds, match the thumbnail |
| Short sessions | Loop is not satisfying, or a wall in the economy | Sound, effect and shake on every action, then pacing |
| Low day 1 | Onboarding or no reason to return | Funnel on each tutorial step, fix the worst step, unfinished goal at logout |
| Low day 7 | Not enough content or status | Longer goals, collections, events, social flex |
| They stay but do not pay | Wrong products or wrong moment | Cheap starter pack, consumables, offer at the moment of wanting |

Caution: small samples lie, and weekends, holidays and ad traffic shift everything. Say how sure you are. Compare the same weekdays.

## Prove the fix before building it

Write it as a hypothesis: "If I add / remove / improve X, stat Y improves" [Tizzy, STATS @ 5:58]. Then look for three agreeing signals:
1. **Players:** feedback tab, Discord, watching live servers, and tiny videos of kids playing the game
2. **Numbers:** funnels, and first session retention to find the exact minute people leave
3. **Competitors:** does the leader in this niche have it?

One signal is a guess, three is a plan. Ship, check, then keep or revert.

## Decide

- **Fix:** one step is clearly broken and the rest is at benchmark or better.
- **Scale:** clicks, session time and day 1 are all at benchmark or better. Bring in growth.
- **Kill or park:** two or three real fixes in a row moved nothing. Save what was learned and reuse the systems.

One change at a time where possible, otherwise you never learn what worked.

## Update rhythm

Patches any day. Updates weekly for a hot game, later every two weeks [Tizzy, LIVEOPS @ 1:46 - 2:07]. Roblox's own guidance is calmer: every two weeks to a month, each under about three weeks of work. Pick what this team can sustain, since a solo dev on a weekly schedule burns out.

Tizzy's week: Saturday launch and plan, Sunday assign, Monday to Wednesday build, Thursday ready, Friday playtest with 8 to 10 core players [Tizzy, LIVEOPS @ 10:36]. Every update needs one headline a player can repeat, something for new players and something for veterans, and fresh thumbnails. Never wipe or devalue what players earned or bought.

## Output

- **Bottleneck** in one line, with the number and its benchmark
- **Decision:** fix, scale or kill, and confidence
- **This week:** 1 to 3 changes, each with the metric it should move and by how much
- **Next 4 weeks:** update calendar with headlines
- **Missing data** that would change this answer
