# CLAUDE.md

## Project
Reproduce and extend selected results from Zou et al. (2023), "Representation Engineering: A Top-Down Approach to AI Transparency" (arXiv:2310.01405). Core methods (activation collection, LAT reading vectors, representation control) are written in plain PyTorch and Hugging Face transformers; evaluations run in Inspect. End product: this public repo and a short write-up.

## Roles
- I write the core code: anything in src/repe_inspect that implements the paper's methods, scorers or evals. You explain, review and debug it. Do not write core code unless I ask; when stuck, prefer hints and questions over full solutions.
- You may write plumbing (packaging, config, scripts, notebook runners, CI). Say "plumbing" when you do.

## Working rules
- Check current documentation before using any API (Inspect, transformers, torch); say what you checked.
- Use uv for everything: `uv add`, `uv run`, `uv sync`. Never pip install into the environment.
- Tests run on a tiny model (e.g. gpt2) on CPU and must stay fast.
- Reproduce first, extend later. Any deviation from the paper goes in LOG.md.
- Ask before editing more than two files or restructuring anything.
- Do not commit or push unless I ask. Never read or edit .env.
- Flag anything that would cost money (paid GPUs, API calls).

## Writing in docs (*.md)
- Suggestions about my text go in your reply, not into the file.

## Environment
- Line endings are LF (enforced by .gitattributes).

## Key files
- PLAN.md: scope and milestones.
- LOG.md: dated decisions, deviations from the paper, results.