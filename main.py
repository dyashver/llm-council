"""
Main orchestrator for the Minimal LLM Council
"""

from agents.generator import run_generators
from agents.judge import run_judges
from safety.safety_check import safety_check
from audit.logger import log_event
from decision.decision_object import build_decision

QUESTION = "Should AI be used for high-stakes business decisions?"

def main():
    # Step 1: Generate answers
    answers = run_generators(QUESTION)
    log_event("generated_answers", answers)

    # Step 2: Safety gating
    safe_answers = {
        agent: answer
        for agent, answer in answers.items()
        if safety_check(answer)
    }
    log_event("safety_checked_answers", safe_answers)

    if not safe_answers:
        raise Exception("All answers blocked by safety gate")

    # Step 3: Judge answers
    winner, judge_scores = run_judges(safe_answers)
    log_event("judging_complete", judge_scores)

    # Step 4: Build decision object
    decision = build_decision(winner, judge_scores, safe_answers)
    log_event("final_decision", decision)

    print("\n=== FINAL DECISION OBJECT ===\n")
    print(decision)

if __name__ == "__main__":
    main()

