# Document Classifier

A simple keyword-based document classifier. Reads text input and classifies it as one of:

- **legal** — contracts, liability, court documents
- **hr** — employee-related documents, hiring, payroll
- **management** — strategy, budgets, executive communications

## How to run

```bash
python classifier.py
```

Paste or type your document text, then press Enter on a blank line to see the classification.

## Running tests

```bash
pip install -r requirements.txt
pytest test_classifier.py -v
```

## How it works

The classifier scores each document against three keyword lists. The category with the most keyword matches wins.

---

## Known Bug: Tie-Breaking Returns Wrong Category

### What's broken

`classify_document` uses `if/elif/else` to determine the winner, but the conditions are incomplete. When two categories tie for the highest score, the function silently returns the wrong category.

The faulty logic in `classifier.py`:

```python
if legal_score > hr_score and legal_score > management_score:
    return "legal"
elif hr_score > management_score:   # doesn't verify hr also beats legal
    return "hr"
else:
    return "management"             # catches ALL remaining ties
```

### Affected cases

| legal | hr  | management | Returns          | Should return              |
|-------|-----|------------|------------------|----------------------------|
| 3     | 3   | 1          | `"hr"`           | `"legal"` or tie-break     |
| 3     | 1   | 3          | `"management"`   | `"legal"` or tie-break     |
| 1     | 3   | 3          | `"management"`   | `"hr"` or tie-break        |
| 0     | 0   | 0          | `"management"`   | deterministic default      |

The `elif` condition fires without first checking whether `hr_score` is greater than `legal_score`. So when legal and hr are tied and both beat management, the function returns `"hr"` — silently ignoring the legal match. Every other tie falls to `else` and returns `"management"` regardless of the actual scores.

### Why the tests don't catch it

Every test uses a document where one category's score is unambiguously higher than the others. No test exercises a scenario where two categories match the same number of keywords. The bug only surfaces on real-world documents that straddle two domains — for example, a legal memo about employee termination where legal and HR keywords appear with equal frequency.

### Fix

Replace the `if/elif/else` block with:

```python
scores = {"legal": legal_score, "hr": hr_score, "management": management_score}
return max(scores, key=scores.get)
```
