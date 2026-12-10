import json
from pathlib import Path

SCORE_FILE = Path(__file__).with_name("scores.json")


def load_high_score():
    try:
        data = json.loads(SCORE_FILE.read_text(encoding="utf-8"))
        return int(data.get("high_score", 0))
    except (OSError, json.JSONDecodeError, TypeError, ValueError):
        return 0


def save_high_score(score):
    data = {"high_score": int(score)}
    SCORE_FILE.write_text(
        json.dumps(data, indent=2),
        encoding="utf-8",
    )
