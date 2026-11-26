import json
from pathlib import Path

from model.participant import Player, Team


class Match:
    def __init__(self, match_data, timeline_data):
        pass


def process_match(pathname):
    path = Path(pathname)
    data = json.loads(path.read_text(encoding="utf-8"))
    info = data["info"]

    duration, player_data, team_data = info["gameDuration"], info["participants"], info["teams"]

    return duration, [Player(pi) for pi in player_data], [Team(ti) for ti in team_data]


def process_timeline(pathname):
    path = Path(pathname)
    data = json.loads(path.read_text(encoding="utf-8"))
    frames = data["info"]["frames"]

    for i, frame in enumerate(frames):
        print(frame["timestamp"])
    print(i)
