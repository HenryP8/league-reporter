from config import GAME_DATA_DIR
from data_fetch.fetch_games import save_game_data
from data_fetch.riot import get_game_data, get_matches, get_puuid


if __name__ == "__main__":
    puuid = get_puuid("americas", "Henry", "4247")
    matches = get_matches(puuid)
    if not matches:
        raise SystemExit("No matches found.")

    game, timeline = get_game_data(matches[0])
    save_game_data(GAME_DATA_DIR / matches[0], game, timeline)
