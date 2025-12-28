"""
Builds the final structured Decision Object.
"""

def build_decision(winner, judge_scores, answers):
    """
    Returns a structured decision object
    """
    confidence = round(judge_scores[winner]["average"] / 10, 2)

    decision_object = {
        "selected_answer": winner,
        "confidence": confidence,
        "risks": [
            "LLM hallucination",
            "Bias in training data",
            "Context misunderstanding"
        ],
        "citations": {
            "agent_output": answers[winner],
            "judge_scores": judge_scores[winner]
        }
    }

    return decision_object

