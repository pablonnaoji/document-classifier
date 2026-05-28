import json
import re

import anthropic

import config
from models import ClassificationResult


_SYSTEM_PROMPT = """\
You are a document classification system. Given the text of a document, return a JSON object with exactly these fields:

{
  "doc_type": "<one of: contract, invoice, report, email, memo, policy, form, receipt, letter, resume, other>",
  "sensitivity": "<one of: public, internal, confidential, restricted>",
  "confidence": <float between 0.0 and 1.0>,
  "reasoning": "<one or two sentences explaining your classification>"
}

Sensitivity guidelines:
- public: safe to share externally, no personal or business-sensitive data
- internal: general company information, not for public release
- confidential: sensitive business data, personal information, financial details
- restricted: highly sensitive — legal, medical, HR, regulated data, trade secrets

Confidence guidelines:
- 0.9–1.0: document content clearly and unambiguously matches one type
- 0.7–0.89: good match but some ambiguity
- 0.5–0.69: multiple types could apply, best guess
- below 0.5: very uncertain, minimal signal

Respond with ONLY the JSON object. No markdown, no extra text."""


def classify(file_path: str, text: str) -> ClassificationResult:
    if not config.ANTHROPIC_API_KEY:
        raise EnvironmentError("ANTHROPIC_API_KEY is not set")

    preview = text[:500].replace("\n", " ").strip()
    truncated = text[:8000]

    client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)

    message = client.messages.create(
        model=config.MODEL,
        max_tokens=256,
        system=_SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"Classify this document:\n\n{truncated}",
            }
        ],
    )

    raw = message.content[0].text.strip()
    parsed = _parse_response(raw)

    return ClassificationResult(
        file_path=file_path,
        doc_type=_validated_doc_type(parsed["doc_type"]),
        sensitivity=_validated_sensitivity(parsed["sensitivity"]),
        confidence=_validated_confidence(parsed["confidence"]),
        reasoning=str(parsed.get("reasoning", "")),
        extracted_text_preview=preview,
    )


def _parse_response(raw: str) -> dict:
    # Strip markdown code fences if the model wraps its output
    cleaned = re.sub(r"```(?:json)?\s*|\s*```", "", raw).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Model returned non-JSON response: {raw!r}") from exc


def _validated_doc_type(value: str) -> str:
    v = value.lower().strip()
    if v not in config.DOCUMENT_TYPES:
        return "other"
    return v


def _validated_sensitivity(value: str) -> str:
    v = value.lower().strip()
    if v not in config.SENSITIVITY_LEVELS:
        return "internal"
    return v


def _validated_confidence(value) -> float:
    try:
        f = float(value)
    except (TypeError, ValueError):
        return 0.0
    return max(0.0, min(1.0, f))
