from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class ClassificationResult:
    file_path: str
    doc_type: str
    sensitivity: str
    confidence: float
    reasoning: str
    extracted_text_preview: str
    classified_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    routed_to: Optional[str] = None  # "stored" | "review_queue"

    def to_dict(self) -> dict:
        return {
            "file_path": self.file_path,
            "doc_type": self.doc_type,
            "sensitivity": self.sensitivity,
            "confidence": self.confidence,
            "reasoning": self.reasoning,
            "extracted_text_preview": self.extracted_text_preview,
            "classified_at": self.classified_at,
            "routed_to": self.routed_to,
        }
