"""Local player data. Keep legacy campaign scores beside source checkouts."""
import json
import os
from pathlib import Path
import sys
import tempfile

DATA = (Path(os.environ.get("LOCALAPPDATA", Path.home())) / "SpaceGameUltimate"
        if getattr(sys, "frozen", False) else Path(__file__).resolve().parent)


def _load(name):
    try:
        data = json.loads((DATA / name).read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _save(name, data):
    tmp = None
    try:
        DATA.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", dir=DATA, delete=False) as f:
            tmp = Path(f.name)
            json.dump(data, f)
        tmp.replace(DATA / name)
    except OSError:
        if tmp:
            try:
                tmp.unlink(missing_ok=True)
            except OSError:
                pass


def load_scores():
    return {k: v for k, v in _load("highscores.json").items() if type(v) is int and v >= 0}


def save_scores(scores):
    _save("highscores.json", scores)


def load_settings():
    data = _load("settings.json")
    volume = data.get("volume")
    return {
        "volume": volume if type(volume) is int and 0 <= volume <= 3 else 2,
        "music": data.get("music") is not False,
        "reduced_fx": data.get("reduced_fx") is True,
    }


def save_settings(music, volume, reduced_fx):
    _save("settings.json", dict(music=music, volume=volume, reduced_fx=reduced_fx))
