"""
Human-review interface for low-confidence classifications.

Loads every item from the review queue, presents them one at a time,
and lets the reviewer either confirm the model's guess or correct it.
Accepted results are moved to the stored directory; rejected ones are
left in the queue for later re-processing.
"""

import json
import os
from pathlib import Path

import config
import storage


def run_review_session() -> None:
    queue = storage.load_review_queue()
    if not queue:
        print("Review queue is empty — nothing to review.")
        return

    print(f"\n{'='*60}")
    print(f"  Review queue: {len(queue)} item(s) awaiting review")
    print(f"{'='*60}\n")

    accepted = 0
    skipped = 0

    for item in queue:
        decision = _present(item)
        if decision is None:
            skipped += 1
            continue

        item.update(decision)
        item["routed_to"] = "stored"
        _move_to_stored(item)
        accepted += 1

    print(f"\nReview session complete: {accepted} accepted, {skipped} skipped.")


def _present(item: dict) -> dict | None:
    print(f"File      : {item.get('file_path', 'unknown')}")
    print(f"Classified: {item.get('classified_at', 'unknown')}")
    print(f"Preview   : {item.get('extracted_text_preview', '')[:200]}")
    print(f"Model says: type={item.get('doc_type')}  sensitivity={item.get('sensitivity')}  confidence={item.get('confidence'):.2f}")
    print(f"Reasoning : {item.get('reasoning', '')}")
    print()

    action = _prompt("Accept [a], correct [c], or skip [s]? ").strip().lower()

    if action == "a":
        return {}  # No changes

    if action == "c":
        doc_type = _choose("Document type", config.DOCUMENT_TYPES, item.get("doc_type", "other"))
        sensitivity = _choose("Sensitivity", config.SENSITIVITY_LEVELS, item.get("sensitivity", "internal"))
        return {"doc_type": doc_type, "sensitivity": sensitivity, "confidence": 1.0, "reasoning": "Manually reviewed and corrected."}

    return None  # skip


def _prompt(msg: str) -> str:
    try:
        return input(msg)
    except (EOFError, KeyboardInterrupt):
        return "s"


def _choose(label: str, options: list, current: str) -> str:
    print(f"\n{label} options:")
    for i, opt in enumerate(options, 1):
        marker = " <-- current" if opt == current else ""
        print(f"  {i}. {opt}{marker}")
    raw = _prompt(f"Enter number (default keeps '{current}'): ").strip()
    if raw.isdigit():
        idx = int(raw) - 1
        if 0 <= idx < len(options):
            return options[idx]
    return current


def _move_to_stored(item: dict) -> None:
    _remove_from_queue(item)
    _write_json(item, config.STORAGE_DIR)


def _remove_from_queue(item: dict) -> None:
    queue_dir = Path(config.REVIEW_QUEUE_DIR)
    if not queue_dir.exists():
        return
    for candidate in queue_dir.glob("*.json"):
        try:
            existing = json.loads(candidate.read_text(encoding="utf-8"))
            if existing.get("classified_at") == item.get("classified_at") and existing.get("file_path") == item.get("file_path"):
                candidate.unlink()
                return
        except (json.JSONDecodeError, OSError):
            continue


def _write_json(item: dict, directory: str) -> None:
    Path(directory).mkdir(parents=True, exist_ok=True)
    base = "".join(c if c.isalnum() or c in "-_." else "_" for c in os.path.basename(item.get("file_path", "document"))) or "document"
    dest = Path(directory) / f"{base}.json"
    counter = 1
    while dest.exists():
        dest = Path(directory) / f"{base}_{counter}.json"
        counter += 1
    dest.write_text(json.dumps(item, indent=2), encoding="utf-8")
