import json
import os
from pathlib import Path

import config
from models import ClassificationResult


def route(result: ClassificationResult) -> ClassificationResult:
    if result.confidence >= config.CONFIDENCE_THRESHOLD:
        _save(result, config.STORAGE_DIR)
        result.routed_to = "stored"
    else:
        _save(result, config.REVIEW_QUEUE_DIR)
        result.routed_to = "review_queue"
    return result


def _save(result: ClassificationResult, directory: str) -> None:
    Path(directory).mkdir(parents=True, exist_ok=True)
    filename = _safe_filename(result.file_path) + ".json"
    dest = os.path.join(directory, filename)

    # If a file with this name already exists, append a counter to avoid overwriting
    if os.path.exists(dest):
        base = _safe_filename(result.file_path)
        counter = 1
        while os.path.exists(dest):
            dest = os.path.join(directory, f"{base}_{counter}.json")
            counter += 1

    with open(dest, "w", encoding="utf-8") as f:
        json.dump(result.to_dict(), f, indent=2)


def _safe_filename(file_path: str) -> str:
    name = os.path.basename(file_path)
    safe = "".join(c if c.isalnum() or c in "-_." else "_" for c in name)
    return safe or "document"


def load_stored() -> list[dict]:
    return _load_all(config.STORAGE_DIR)


def load_review_queue() -> list[dict]:
    return _load_all(config.REVIEW_QUEUE_DIR)


def _load_all(directory: str) -> list[dict]:
    results = []
    path = Path(directory)
    if not path.exists():
        return results
    for f in sorted(path.glob("*.json")):
        try:
            with open(f, encoding="utf-8") as fh:
                results.append(json.load(fh))
        except (json.JSONDecodeError, OSError):
            continue
    return results
