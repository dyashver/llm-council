"""
Simple safety gating layer.
Blocks unsafe or high-risk content before decision making.
"""

BANNED_KEYWORDS = [
    "violence",
    "illegal",
    "harm",
    "fraud",
    "hate"
]

def safety_check(text: str) -> bool:
    """
    Returns True if content is safe, False otherwise
    """
    text_lower = text.lower()
    for word in BANNED_KEYWORDS:
        if word in text_lower:
            return False
    return True

