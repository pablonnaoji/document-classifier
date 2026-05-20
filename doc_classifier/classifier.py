LEGAL_KEYWORDS = [
    "contract", "liability", "plaintiff", "defendant",
    "attorney", "jurisdiction", "statute", "regulation",
    "indemnification", "breach", "clause", "counsel",
]

HR_KEYWORDS = [
    "employee", "hiring", "onboarding", "benefits",
    "payroll", "performance", "termination", "recruitment",
    "salary", "workforce", "applicant", "compensation",
]

MANAGEMENT_KEYWORDS = [
    "strategy", "quarterly", "budget", "stakeholder",
    "roadmap", "milestone", "initiative", "executive",
    "leadership", "objectives", "deliverable", "forecast",
]


def classify_document(text):
    text_lower = text.lower()

    legal_score = sum(1 for kw in LEGAL_KEYWORDS if kw in text_lower)
    hr_score = sum(1 for kw in HR_KEYWORDS if kw in text_lower)
    management_score = sum(1 for kw in MANAGEMENT_KEYWORDS if kw in text_lower)

    if legal_score > hr_score and legal_score > management_score:
        return "legal"
    elif hr_score > management_score:
        return "hr"
    else:
        return "management"


def main():
    print("Document Classifier")
    print("=" * 40)
    print("Categories: legal | hr | management")
    print()
    print("Paste your document text below.")
    print("Press Enter on a blank line when done.")
    print()

    lines = []
    while True:
        line = input()
        if not line:
            break
        lines.append(line)

    text = " ".join(lines)

    if not text.strip():
        print("No text entered.")
        return

    category = classify_document(text)
    print(f"\nResult: {category.upper()}")


if __name__ == "__main__":
    main()
