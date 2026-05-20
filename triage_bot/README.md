# Chat Triage Bot

A keyword-based chat triage bot that routes incoming messages to a priority level.

## Priority Levels

| Level | Severity | Example keywords |
|-------|----------|-----------------|
| P1    | Critical | outage, down, critical, emergency, urgent, crash, breach |
| P2    | High     | slow, error, bug, broken, failing, degraded, issue |
| P3    | Low      | everything else |

## How to Run

**Interactive mode** — enter messages one at a time:

```bash
python triage_bot/triage_bot.py
```

**Single message** — pass the message as a CLI argument:

```bash
python triage_bot/triage_bot.py "Production is down, customers cannot log in"
```

## Examples

```
$ python triage_bot/triage_bot.py "system outage affecting all users"
Priority: P1

$ python triage_bot/triage_bot.py "login page is slow for some users"
Priority: P2

$ python triage_bot/triage_bot.py "I have a question about the dashboard"
Priority: P3
```
