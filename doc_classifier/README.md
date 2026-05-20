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

## How it works

The classifier scores each document against three keyword lists. The category with the most keyword matches wins. If no keywords are found, it defaults to whichever category `max()` resolves first (implementation-defined for ties).
