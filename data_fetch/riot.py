from urllib.parse import quote

import requests
import json
from pathlib import Path

from config import RIOT_API_KEY


def _get(url, params=None):
    res = requests.get(url, headers={"X-Riot-Token": RIOT_API_KEY}, params=params, timeout=10)
    res.raise_for_status()
    return res.json()


def get_puuid(region, username, tag):
    url = f"https://{region}.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{quote(username)}/{quote(tag)}"
    return _get(url)["puuid"]


def get_matches(puuid, region="americas", count=20):
    url = f"https://{region}.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids"
    return _get(url, params={"count": count})


def get_game_data(match_id, region="americas"):
    base = f"https://{region}.api.riotgames.com/lol/match/v5/matches/{match_id}"
    game = _get(base)
    timeline = _get(f"{base}/timeline")
    return game, timeline


def save_game_data(fn_prefix, match_data, timeline_data):
    path_match, path_timeline = [Path(f"{fn_prefix}_{type}.json") for type in ("match", "timeline")]
    path_match.write_text(json.dumps(match_data, indent=4), encoding="utf-8")
    path_timeline.write_text(json.dumps(timeline_data, indent=4), encoding="utf-8")
