This repository is for a personal project, built to the standard of a real product and shared with a small private group of friends. It acts like a coach reviewing a player's op.gg, and will:
1. fetch a player's recent League of Legends games (match + timeline) via the Riot API
2. build a player profile across those games and identify the recurring habits costing them games
3. use a claude harness to explain the top one or two things to work on, backed by evidence from specific games and moments
4. iterate with the user to answer any questions they may have, including build and pick advice backed by on-demand meta stats
5. track whether those habits improve over time

Product principles:
- The player is the core unit of analysis. Individual games are evidence for patterns.
- Python computes stats and patterns. Claude interprets a compact profile and should not receive raw timelines by default.
- Every coaching claim must trace to real match data (game and timestamp where applicable).
- Only make claims the data supports. Timelines are suitable for deaths, objectives, gold/XP swings, builds, vision, and champion pool. Positions are sampled once per minute, so do not claim to judge mechanics, wave management, or what a player could see.
- Prefer meaningful comparisons: lane opponent differences, the player's wins vs. losses, and their trend over time.
- Riot match and timeline data is the source of truth for what a player did. External meta stats are labeled benchmarks (source, rank filter, patch, fetch date, sample size) and are never evidence of what happened in a game.
- Present builds and picks as options with tradeoffs. Do not dictate player decisions.

This project will be broken up into the following stages:
1. reliable multi-game ingestion and Claude API call framework.................IN PROGRESS
   - Riot ID -> PUUID via Account-V1 (with correct regional routing)
   - PUUID -> recent match IDs, filtered to the queues that count toward a profile
   - fetch both the match JSON and the timeline JSON for each game
   - handle Riot rate limits (429 / Retry-After) and skip games already stored
   - Data Dragon lookup to map champion/item/rune IDs to names (matching the game's patch version)
   - store fetched games in SQLite, using Riot IDs as the stable player reference (treat PUUIDs as specific to an API key)
   - dependency file and reliable entry points
   - basic Claude API call
2. per-game summaries and cross-game player profile............................NOT STARTED
3. first structured coach review, tested on the developer's own games..........NOT STARTED
4. evaluation framework (claims are grounded, patterns recur, advice useful)...NOT STARTED
5. tool loop for drill-downs and follow-up questions...........................NOT STARTED
   - add a read-only meta stats tool using OP.GG's MCP server (https://mcp-api.op.gg/mcp, no API key as of 2026-11-23), called only when a build or pick question arises
   - use it for champion builds, runes, skills, counters, synergies, lane tiers, and matchup guides. Do not scrape lolalytics or u.gg
   - champion analysis supports exact rank and `_plus` filters (e.g. `emerald`, `emerald_plus`). Matchup guides have no rank filter
   - only current-patch stats are available, so store the patch and fetch date and do not present them as the meta at the time of an older game
   - do not use OP.GG for player match evidence: it has no kill, objective, or purchase timelines, and its match list can lag
   - enforce minimum sample sizes, account for late-item survivorship bias, and do not trust response class labels when parsing (some sections are mislabeled)
6. thin web app and private beta with friends..................................NOT STARTED
   - before inviting friends, check Riot's League-specific policy, including whether match data may be sent to an AI provider
   - before inviting friends, confirm OP.GG permits this data use and find its rate limits (its MIT license covers the server code, and no data terms or limits are documented there)
   - do not show Augment or Arena item win rates (Riot policy), and exclude OP.GG's ARAM augment tool
   - register the product for a personal API key and keep the app invite-only (public access, including open betas, requires a production key)
   - keep all API keys server-side, show Riot's required legal notice, and do not build an MMR/Elo estimate
   - cache reviews, set per-user Claude usage limits, and collect feedback on each insight
7. habit tracking across visits................................................NOT STARTED
8. polish based on friends' feedback...........................................NOT STARTED

For stages 1-5, everything should be written in python. From stage 6 onward, the backend stays in python and the frontend tech stack may be chosen to fit the use case.

Secrets (API keys) live in .env and are loaded with python-dotenv. Never hardcode keys in source files.

You should make no code changes unless explicitly told.

Do NOT run any git commands unless explicitly asked.
