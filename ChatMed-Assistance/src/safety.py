# Simple high-risk keyword detector
HIGH_RISK_KEYWORDS = [
    "chest pain", "trouble breathing", "severe bleeding", "unconscious"
]

def is_high_risk(question: str) -> bool:
    question_lower = question.lower()
    return any(keyword in question_lower for keyword in HIGH_RISK_KEYWORDS)
