import sys


P1_KEYWORDS = [
    "outage", "down", "critical", "emergency", "urgent",
    "crash", "breach", "loss", "failure", "incident",
]

P2_KEYWORDS = [
    "slow", "error", "bug", "broken", "failing",
    "degraded", "issue", "problem", "incorrect", "wrong",
]


def triage(message):
    words = message.lower().split()

    for word in words:
        if word in P1_KEYWORDS:
            return "P1"

    for word in words:
        if word in P2_KEYWORDS:
            return "P2"

    return "P3"


if __name__ == "__main__":
    if len(sys.argv) > 1:
        msg = " ".join(sys.argv[1:])
        print(f"Priority: {triage(msg)}")
    else:
        print("Chat Triage Bot — enter a message to classify (Ctrl+C to quit)")
        print("Priority levels: P1 (critical)  P2 (high)  P3 (low)\n")
        while True:
            try:
                msg = input("Message: ").strip()
                if msg:
                    print(f"  -> {triage(msg)}\n")
            except (KeyboardInterrupt, EOFError):
                print("\nExiting.")
                break
