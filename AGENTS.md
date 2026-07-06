# AGENTS.md

## Cursor Cloud specific instructions

This repository contains a minimal **blackjack-counting** Python package under `blackjack-counting/`. There are no external services, databases, or Docker dependencies.

### Project layout

- `blackjack-counting/blackjack_counting/` — Hi-Lo counter library, CLI, and demo
- `blackjack-counting/tests/` — `unittest` suite

### Common commands

Run from `blackjack-counting/` with `PYTHONPATH=.` (or install editable if you add that workflow later):

| Task | Command |
|------|---------|
| Tests | `PYTHONPATH=. python -m unittest discover -s tests -v` |
| Demo | `PYTHONPATH=. python -m blackjack_counting.demo` |
| CLI | `PYTHONPATH=. python -m blackjack_counting.cli` |

Requires **Python 3.10+**. No pip dependencies.

### GitHub notes

The Cloud Agent GitHub token can **push to** `kvndoshi/test` but cannot **create new repositories**. To host `blackjack-counting` as its own **private** GitHub repo, create the repo in the GitHub UI and push this directory, or grant the integration `repo` scope with repository-creation permissions.
