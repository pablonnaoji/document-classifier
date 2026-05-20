# Known Bugs

## Punctuation breaks keyword matching

**Symptom:** A message containing a P1 or P2 keyword that is directly followed
by punctuation (comma, exclamation mark, etc.) is routed to the wrong priority
level.

**Example:**

```
Input:  "We have an outage, it was a failure!"
Actual: P3
Expected: P1
```

**Root cause:** `triage()` tokenizes with `str.split()`, which splits only on
whitespace. The token `"outage,"` (with the trailing comma) is never equal to
the keyword `"outage"`, so the match silently fails.

Affected line in `triage_bot.py`:

```python
words = message.lower().split()   # ← punctuation stays attached to tokens
```

**Reproducing the bug:**

```bash
cd triage_bot
python -m pytest test_triage_bot.py::TestTriage::test_punctuation_adjacent_to_keyword -v
```

Expected output:

```
FAILED test_triage_bot.py::TestTriage::test_punctuation_adjacent_to_keyword
AssertionError: 'P3' != 'P1'
```

**The fix (intentionally not applied on this branch):**

Strip trailing punctuation from each token before the keyword lookup:

```python
word = word.strip(".,!?;:")
```
