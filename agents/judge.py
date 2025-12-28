"""
Mock judge agents (no API calls).
Provides scoring with average for decision object compatibility.
"""

def judge_answer(answer):
    scores = {
        "clarity": 8,
        "reasoning": 7,
        "risk_awareness": 8
    }

    scores["average"] = round(
        (scores["clarity"] + scores["reasoning"] + scores["risk_awareness"]) / 3,
        2
    )

    scores["overall"] = scores["average"]
    return scores


def run_judges(answers):
    scores = {}

    for agent, answer in answers.items():
        scores[agent] = judge_answer(answer)

    winner = max(scores, key=lambda k: scores[k]["overall"])
    return winner, scores

