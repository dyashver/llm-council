# LLM Council – Minimal Decision System

This project is a minimal implementation of a multi-agent decision system using Large Language Models (LLMs).

The goal is **not** to maximize model creativity, but to demonstrate how LLMs can be structured into a **decision-making pipeline** with separation of concerns, safety gating, evaluation, and auditability.

---

## Why a Council?

Single-model outputs are brittle in high-stakes contexts.  
This system intentionally separates:

- **Generation** (multiple perspectives)
- **Evaluation** (rubric-based judging)
- **Decision** (confidence-weighted selection)

This avoids single-model dominance and makes decision logic inspectable.

---

## System Architecture

### 1. Generator Agents
Three independent agents produce answers from different perspectives:

- Logical Agent – structured, analytical reasoning
- Creative Agent – alternative framing and synthesis
- Risk-Aware Agent – downside and failure-mode analysis

Each agent operates independently to reduce correlated failure.

---

### 2. Safety Gate
All generated outputs pass through a safety filter before evaluation.

This ensures unsafe or non-compliant responses are excluded early in the pipeline rather than corrected post-hoc.

---

### 3. Judge Layer
Two judges evaluate each safe answer using a fixed rubric:

- Clarity
- Reasoning quality
- Risk awareness

Judges return structured scores, including an average used for confidence estimation.

> Note: Judges are currently deterministic (mocked) to enable reproducible evaluation and testing of decision logic independent of model variance.

---

### 4. Decision Object
The final output is a structured decision object containing:

- Selected answer
- Confidence score
- Known risks
- Citations (agent output + judge scores)

This format is designed for downstream consumption by humans or systems.

---

## Auditability
Every run produces an audit log capturing execution steps.

This allows traceability of how a decision was produced and supports post-hoc review.

---

## Mock Mode
LLM calls are mocked by design in this implementation.

This enables:
- Deterministic testing
- Cost-free evaluation
- Clear separation between system logic and model providers

Production deployments can swap mocks with live model calls without changing system structure.

---

## Future Extensions
- Replace mock judges with LLM-based evaluators
- Add confidence calibration across runs
- Introduce disagreement-aware arbitration
- Persist decision history for longitudinal analysis

---

## Running the Project

```bash
python main.py

