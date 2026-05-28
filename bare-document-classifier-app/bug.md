# Bug Report

## Title
Routing condition is inverted — high-confidence results go to the review queue, low-confidence results are auto-stored

## Location
`storage.py`, function `route()`, line 10

## Description
The operator in the confidence threshold check is `<` when it should be `>=`.

```python
# Buggy (current)
if result.confidence < config.CONFIDENCE_THRESHOLD:
    _save(result, config.STORAGE_DIR)
    result.routed_to = "stored"
else:
    _save(result, config.REVIEW_QUEUE_DIR)
    result.routed_to = "review_queue"

# Correct
if result.confidence >= config.CONFIDENCE_THRESHOLD:
    _save(result, config.STORAGE_DIR)
    result.routed_to = "stored"
else:
    _save(result, config.REVIEW_QUEUE_DIR)
    result.routed_to = "review_queue"
```

## Behavior

| Confidence | Expected destination | Actual destination |
|---|---|---|
| >= 0.80 (high) | `results/stored/` | `results/review_queue/` |
| < 0.80 (low) | `results/review_queue/` | `results/stored/` |

## Why it is hard to spot
- No exception is raised. The app runs without errors.
- Results are still saved to disk and `routed_to` is still set to a valid string.
- The printed output (`-> stored` / `-> review_queue`) matches `routed_to`, so the terminal log *looks* internally consistent.
- The mismatch only becomes visible when you check which files end up in which directory and cross-reference confidence scores — a step that is easy to skip during casual testing.

## Impact
Every document is misrouted. Uncertain classifications are stored as if they were trustworthy; trustworthy classifications are held for human review. This defeats the entire purpose of the confidence threshold and would expose low-quality labels in downstream systems.

## Fix
Change `<` to `>=` on line 10 of `storage.py`.
