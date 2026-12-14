# Changelog

## 1.0.0 — 2026-12-14

First public release.

- Seven modes: system prompt, user prompt, iterate, evaluate, compare, variables, image prompt.
- Five invariants in every mode: rewrite rather than execute, keep placeholders, keep hard constraints, keep intent and language, state assumptions.
- `scripts/check_placeholders.py`, which confirms an optimized prompt kept every `{{placeholder}}`.
- PowerShell installer (`scripts/install.ps1`, with `-Target`) and a macOS/Linux copy command.
- Eval suite in `evals/`: baseline (without the skill), green (with it), held-out and review runs.
