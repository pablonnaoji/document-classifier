import os

ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
MODEL = "claude-sonnet-4-6"

CONFIDENCE_THRESHOLD = 0.80

STORAGE_DIR = os.path.join(os.path.dirname(__file__), "results", "stored")
REVIEW_QUEUE_DIR = os.path.join(os.path.dirname(__file__), "results", "review_queue")

SUPPORTED_EXTENSIONS = {".txt", ".pdf", ".docx", ".csv", ".json", ".md", ".html"}

DOCUMENT_TYPES = [
    "contract",
    "invoice",
    "report",
    "email",
    "memo",
    "policy",
    "form",
    "receipt",
    "letter",
    "resume",
    "other",
]

SENSITIVITY_LEVELS = ["public", "internal", "confidential", "restricted"]
