class TriageBot:
    def __init__(self):
        self.priority_keywords = {
            'P1': ['outage', 'down', 'critical', 'emergency', 'urgent', 'crash', 'breach', 'loss', 'failure', 'incident'],
            'P2': ['slow', 'error', 'bug', 'broken', 'failing', 'degraded', 'issue', 'problem', 'incorrect', 'wrong'],
            'P3': ['question', 'help', 'inquiry', 'feature', 'request', 'update', 'info', 'how', 'when', 'wondering'],
        }

    def triage(self, message):
        text = message.lower()
        scores = {priority: 0 for priority in self.priority_keywords}

        words = text.split()
        for word in words:
            for priority, keywords in self.priority_keywords.items():
                if word in keywords:
                    scores[priority] += 1

        for priority in ['P1', 'P2', 'P3']:
            if scores[priority] > 0:
                return priority

        return 'P3'


if __name__ == "__main__":
    import sys

    bot = TriageBot()

    if len(sys.argv) > 1:
        message = " ".join(sys.argv[1:])
        priority = bot.triage(message)
        print(f"Priority: {priority}")
    else:
        print("Chat Triage Bot - Enter messages to triage (Ctrl+C to quit)")
        print("Priority levels: P1 (critical), P2 (high), P3 (low)\n")
        while True:
            try:
                message = input("Message: ")
                if message.strip():
                    priority = bot.triage(message)
                    print(f"  -> Routed to: {priority}\n")
            except (KeyboardInterrupt, EOFError):
                print("\nExiting.")
                break
