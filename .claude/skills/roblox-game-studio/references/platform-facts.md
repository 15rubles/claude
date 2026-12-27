# Roblox platform facts

Official Roblox sources, checked 2026-12-27 through search excerpts, not full page reads. Cite as `[Roblox]` with the link. **Verify** means it changes often or sources conflicted: check the live page or Creator Hub before the user spends money or submits anything.

## Contents
1. Discovery  2. Thumbnails  3. Reaching under-16 players  4. Publishing  5. Ads  6. Monetization  7. Paid random items  8. Payout  9. Analytics  10. Live ops  11. IP

## 1. Discovery (Home, "Recommended for You")

- Two stages: retrieval picks candidate games, then ranking orders them for each player. No single signal decides. ([Discovery](https://create.roblox.com/docs/discovery))
- Top signals: play-through rate, first-play bounce rate, play days, playtime per user. Also important: co-play days, qualified play sessions, spend days, Robux spent per user.
- Signals are averaged per user, so a small game can compete.
- They are measured only on players who came from Recommended for You. **Players from ads do not count toward ranking.**
- Windows: day 1, days 2-7, days 8-28. New games do not have to wait 28 days. ([FAQ](https://create.roblox.com/docs/discovery-faq))
- 2026 changes lean further toward long-term retention and deeper engagement after the click, away from raw clicks. ([newsroom](https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox), [long-term retention](https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575)) **Verify** for newer posts.
- Genre tags are not a ranking factor, but wrong tags cause bounces, which are.

## 2. Thumbnails

- Up to 5 active. Personalization starts at 2 or more: Roblox tests them and favors the winner per audience. ([docs](https://create.roblox.com/docs/production/publishing/thumbnails))
- A custom thumbnail is required to get Home impressions at all.
- Roblox reports an average lift of about 8.5% to 12% in qualified play-through rate. ([post](https://devforum.roblox.com/t/live-now-personalize-your-thumbnails-to-attract-more-users/3257233))
- Do not restart a test within 7 days. Keep the current best thumbnail in every new test. ([staff tips](https://devforum.roblox.com/t/5-tips-from-roblox-staff-to-get-the-most-out-of-thumbnail-personalization/3471689))
- Thumbnails must show the game accurately and suit all ages or 9+.

## 3. Reaching under-16 players - verify every time

This is the biggest launch hurdle for a new game, and the number keeps moving.

- A new game first reaches only age-checked players 16+. To open to younger players (Roblox Kids and Select) it has to pass an evaluation that includes a count of **highly engaged players**.
- Highly engaged player: an age-checked 16+ user who made a minimum purchase anywhere on Roblox in the last 60 days. They do not have to spend in your game.
- Threshold history: 500 (May 2026), then [250](https://devforum.roblox.com/t/highly-engaged-player-threshold-drops-to-250/4820164) (August 2026), with a drop to [100](https://devforum.roblox.com/t/a-simpler-path-to-publish-plus-invite-early-testers/4930524) announced for November 2026. The [help page](https://en.help.roblox.com/hc/en-us/articles/203313890-How-to-Publish-Games-on-Roblox) shows 100. Confirm in Creator Hub.
- Staying eligible needs far fewer: 25, by the last figure found.
- A paid expedited review is mentioned on the forum. Terms not confirmed.
- What it means: the first players who count are 16+ and spenders. A game that only appeals to young kids has a harder start.

## 4. Publishing

- Requirements: account in good standing and at least 2 days old, creator age check, and the Maturity and Compliance Questionnaire (Creator Hub > Publish settings > Content rating). ([publishing](https://create.roblox.com/docs/production/publishing/publish-experiences-and-places), [content maturity](https://create.roblox.com/docs/production/promotion/experience-guidelines))
- Since December 2025 creators must also meet one of several eligibility criteria, such as ID verification or a recent real-money purchase. ([post](https://devforum.roblox.com/t/new-requirements-to-publish-and-update-public-experiences/4143953)) **Verify.**
- Unrated games are not playable.
- [Experience Betas](https://devforum.roblox.com/t/a-new-way-to-test-before-launch-experience-betas/4144485) allow public testing before launch. They need the questionnaire too.

## 5. Ads - verify prices in Ads Manager

- Sponsored ads bill per play, by second-price auction. A play counts if the user joins within an hour of clicking. ([post](https://devforum.roblox.com/t/sponsored-experiences-moving-to-ads-manager/2661756))
- 1 ad credit = 285 Robux, 10 credit minimum purchase, not convertible back. Staff stated a campaign minimum of 5 credits a day for 2 days. Some developers reported 20 in practice.
- Ads cannot buy ranking directly, since ad players are excluded from ranking signals. They buy data, early players, and progress toward section 3.

## 6. Monetization

- Tools: passes (permanent), developer products (repeatable), subscriptions, private servers, rewarded ads where eligible.
- [Managed pricing](https://create.roblox.com/docs/production/monetization/managed-pricing) combines price optimization and regional pricing. Price optimization usually needs about 60,000 transactions in 30 days, so new games set prices by hand.
- Regional prices never exceed your default and go as low as 30% of it. On by default for passes, opt-in for developer products.
- Read prices from the API at runtime. A hardcoded price in the UI will be wrong for someone.

## 7. Paid random items

([policy](https://create.roblox.com/docs/production/monetization/paid-random-items), [2026 clarification](https://devforum.roblox.com/t/clarifying-requirements-for-paid-random-items/4654622))
- Show exact odds as percentages adding to 100% before purchase. This includes indirect purchases such as keys and spins bought with Robux.
- Luck boosts must state their numeric effect, and shown odds must update while active.
- Every outcome must give something. No empty results.
- Check `ArePaidRandomItemsRestricted` with `PolicyService:GetPolicyInfoForPlayerAsync` and give restricted players a fair alternative: earn it free, fixed order, or buy the item directly.

## 8. Payout (DevEx) - verify

- Minimum 30,000 earned Robux, age 13+, verified email, tax form. ([help](https://en.help.roblox.com/hc/en-us/articles/13061189551124-Developer-Exchange-Help-and-Information-Page))
- Standard rate $0.0038 per Robux, so 30,000 is about $114. Eligible spend from age-checked US players over 18 pays $0.0054. ([post](https://devforum.roblox.com/t/introducing-the-us-18-devex-rate-earn-42-more-on-spend-from-18-us-players/4607091))

## 9. Analytics

- Compare with the "similar games" benchmark in your own dashboard, not with a number from a video. Aim for session time and day 1 retention at or above it. ([retention](https://create.roblox.com/docs/production/analytics/retention))
- Low day 1 retention usually points to onboarding, core loop or performance. Low day 7 points to progression.
- Track completion of each onboarding step to find where new players quit.
- [Experiments](https://create.roblox.com/docs/production/experiments) can A/B test in-game changes.

## 10. Live ops

- Small content releases, each under about three weeks of work, every two weeks to a month. ([planning](https://create.roblox.com/docs/production/game-design/liveops-planning), [updates](https://create.roblox.com/docs/production/game-design/content-updates))
- Update announcements: 60 characters, at most one every three days. Events let players opt into a start notification. ([events](https://create.roblox.com/docs/production/promotion/experience-events))
- Judge an event by comparing the week before with the week after.

## 11. IP

- Unauthorized use of someone's IP gets removed, and repeat or serious infringement can end the account. Protection covers original, distinctive elements, not general ideas. ([guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines))
- Reworking a copy, including with AI, does not make it safe.
- A [licensing catalog](https://devforum.roblox.com/t/introducing-the-licenses-catalog-for-game-changing-ip-partnerships/3816457) offers a legal route to known IP.
