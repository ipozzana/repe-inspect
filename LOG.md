# Log

## 2026-12-15: First Inspect run
- Smoke test: examples/hello_inspect.py on Qwen2.5-0.5B-Instruct, local GPU, greedy; 3/3 correct.
- Issue: transformers 5.27 loads Hub kernels (liger-kernels, needs Triton) on CUDA; Triton has no Windows support. Fix: pass use_kernels=false (-M use_kernels=false). Make this a default in our own runner later.
- Decision: stay on native Windows. Switch to WSL if we need a Linux-only tool (vLLM, FlashAttention, Triton) or hit a blocker without a simple workaround.
- Decision: logs/ ignored by git; reported runs will be copied to results/.

## 2026-12-14: Setup
- Decision: two layers. Core RepE code in plain PyTorch hooks (no TransformerLens or nnsight for now) for transparency and learning; Inspect as the evaluation harness.
- Decision: Python 3.13 (3.12 still allowed in pyproject for Kaggle compatibility).
- Decision: uv for environment and dependencies; uv.lock committed.
- Decision: LF line endings everywhere via .gitattributes.
- Decision: torch 2.14.1+cu130 from the PyTorch cu130 index (local GPU needs Blackwell support; sm_120 confirmed). Open issue: Kaggle drivers may not support cu130; revisit when setting up the Kaggle runner.
- Note: the paper scores TruthfulQA MC1 by summed answer log-probabilities; the inspect_evals TruthfulQA task uses letter choice instead, so a custom scorer will be needed.