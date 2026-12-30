"""Small helpers shared by the generator and the consumers. The app talks to them through files in /data."""
import json
import os
from pathlib import Path

BROKER = "kafka:9092"
TOPIC = "orders"
PARTITIONS = 3
DATA = Path("/data")


def read_control():
    """What the app's buttons currently say."""
    try:
        return json.loads((DATA / "control.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def write_json(path, value):
    """Write then rename, so the app never reads half a file. A locked file is skipped: the next second writes it again."""
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_suffix(f".{os.getpid()}.tmp")
    try:
        part.write_text(json.dumps(value), encoding="utf-8")
        os.replace(part, path)
    except OSError:
        pass
