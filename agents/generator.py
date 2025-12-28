"""
Mock generator agents (no API calls).
Used when API quota is unavailable.
"""

def generate_answer(question, role):
    if role == "logical":
        return "From a logical perspective, AI can support high-stakes decisions when combined with human oversight and clear accountability."

    if role == "creative":
        return "AI can act like a strategic advisor in high-stakes decisions, offering perspectives humans may overlook, but it should never replace final human judgment."

    if role == "risk-aware":
        return "Using AI in high-stakes decisions introduces risks like bias and over-reliance, so strict governance and auditability are essential."

def run_generators(question):
    return {
        "logical_agent": generate_answer(question, "logical"),
        "creative_agent": generate_answer(question, "creative"),
        "risk_agent": generate_answer(question, "risk-aware")
    }

