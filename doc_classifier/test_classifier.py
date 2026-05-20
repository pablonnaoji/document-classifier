from classifier import classify_document


def test_legal_document():
    text = (
        "The contract includes a liability clause. "
        "The plaintiff's attorney filed under the applicable jurisdiction statute."
    )
    assert classify_document(text) == "legal"


def test_hr_document():
    text = (
        "New employee onboarding includes benefits enrollment and payroll setup. "
        "Salary details are part of the recruitment offer."
    )
    assert classify_document(text) == "hr"


def test_management_document():
    text = (
        "Our quarterly strategy outlines the budget roadmap. "
        "Executive leadership will present key milestones to all stakeholders."
    )
    assert classify_document(text) == "management"


def test_case_insensitive_legal():
    assert classify_document("The CONTRACT specifies LIABILITY for any BREACH.") == "legal"


def test_case_insensitive_hr():
    assert classify_document("EMPLOYEE TERMINATION requires review of COMPENSATION.") == "hr"


def test_case_insensitive_management():
    assert classify_document("QUARTERLY BUDGET review with EXECUTIVE LEADERSHIP.") == "management"


def test_single_keyword_legal():
    assert classify_document("This is a contract.") == "legal"


def test_single_keyword_hr():
    assert classify_document("Review the employee file.") == "hr"


def test_single_keyword_management():
    assert classify_document("Discuss our strategy.") == "management"


def test_highest_score_wins():
    # legal gets 4 keywords, hr gets 1 — legal should win clearly
    text = (
        "The contract and liability clause are a breach of the statute "
        "and fall within the court's jurisdiction. One employee was involved."
    )
    assert classify_document(text) == "legal"


def test_no_keywords_defaults_to_management():
    # No keywords match — all scores are 0, falls to else branch
    assert classify_document("The quick brown fox jumps over the lazy dog.") == "management"
