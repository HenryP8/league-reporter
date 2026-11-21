This repository is for a personal project which will:
1. get a JSON file of a league of legends game (match + timeline) via the Riot API
2. analyze the game via a claude harness to determine what improvements could be made
3. iterate with the user to answer any questions they may have

This project will be broken up into the following stages:
1. setup of basic Riot API game fetching and Claude API call framework.........IN PROGRESS
   - Riot ID -> PUUID via Account-V1 (with correct regional routing)
   - PUUID -> recent match IDs
   - fetch both the match JSON and the timeline JSON for a game
   - Data Dragon lookup to map champion/item/rune IDs to names (matching the game's patch version)
   - save fetched games to data/
   - basic Claude API call
2. setup evaluation framework for league of legends game analysis..............NOT STARTED
3. processing of game timelines to shrink size.................................NOT STARTED
4. build a bare tool loop harness..............................................NOT STARTED
5. identify, evaluate, and build tools for game analysis.......................NOT STARTED
6. finish out harness creation.................................................NOT STARTED
7. ui to allow users to access the harness.....................................NOT STARTED
8. fullstack webapp to allow the user to access the harness....................NOT STARTED

For the initial stages (1-6), everything should be written in python. In later stages (7-8), the tech stack may change to adapt to specific use cases.

Secrets (API keys) live in .env and are loaded with python-dotenv. Never hardcode keys in source files.

You should make no code changes unless explicitly told.

Do NOT run any git commands unless explicitly asked.