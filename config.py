import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()

RIOT_API_KEY = os.getenv("RIOT_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

ROOT_DIR = Path(__file__).resolve().parent
DATA_DIR = ROOT_DIR / "data"
GAME_DATA_DIR = DATA_DIR / "game_data"
DDRAGON_DIR = DATA_DIR / "ddragon"
