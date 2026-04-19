# Contributing to bie-ontology

Thanks for considering a contribution. This is a small, opinionated package — not every PR will land, but every well-reasoned one will be read.

## Ground rules

1. **Carve-outs are non-negotiable.** PRs that weaken, remove, or make optional any of the carve-outs listed in NOTICE will be rejected without review. PRs that *add* carve-outs (new jurisdictions, new statutory protections) are warmly welcomed.
2. **Cite your changes.** New scoring logic, new signal categories, and weight adjustments must cite published research or published statute. The whole point of this package is auditability — undocumented heuristics defeat the goal.
3. **Don't add code paths that can't be explained to a jury.** If a reviewer can't articulate why a signal contributes the way it does, the signal doesn't ship.

## How to propose a change

- **Bug fixes:** open a PR with a failing test, then the fix.
- **New carve-outs:** open an issue first with the statutory citation and jurisdictions affected. We'll discuss before code.
- **Scoring changes:** open an issue first with the research citation and a worked example showing the before/after on representative inputs.
- **New signal categories:** these are major changes. Open an issue with rationale, citations, and proposed carve-outs *before* writing code.

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
ruff check .
ruff format .
mypy src/
```

## What we won't accept

- Removal or weakening of carve-outs (see Ground Rule 1)
- Addition of biometric signal scoring without an accompanying jurisdictional consent flow
- Addition of personal-platform / off-duty signal sources
- Addition of demographic signals or proxies
- "Convenience" features that bypass the explainability layer
- Performance optimizations that compromise audit traceability
