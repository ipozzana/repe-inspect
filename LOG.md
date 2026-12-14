# Log

## 2026-12-14: Setup
- Decision: two layers. Core RepE code in plain PyTorch hooks (no TransformerLens or nnsight for now) for transparency and learning; Inspect as the evaluation harness.
- Decision: Python 3.13 (3.12 still allowed in pyproject for Kaggle compatibility).
- Decision: uv for environment and dependencies; uv.lock committed.
- Decision: LF line endings everywhere via .gitattributes.
- Note: the paper scores TruthfulQA MC1 by summed answer log-probabilities; the inspect_evals TruthfulQA task uses letter choice instead, so a custom scorer will be needed.