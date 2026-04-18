# spike

uv workspace spike repository with one initial package: spike-core.

## Runtime

- Python: 3.14
- uv workspace with root-level developer tooling

## Suggested GitHub Topics

- python
- uv
- monorepo
- poetry-alternative
- ruff
- mypy
- pytest

## Getting started

1. Install dependencies:
   uv sync --group dev
2. Run quality gate:
   uv run poe check
3. Run all tests:
   uv run poe test-all
4. Use notebook sandbox under `packages/spike-experiment/notebooks`

## Common commands

- uv run poe lint
- uv run poe typecheck
- uv run poe test-unit
- uv run poe test-functional
- uv build packages/spike-core

## Experiment Package

`packages/spike-experiment` is intentionally excluded from the uv workspace.
Use it for notebooks and ad-hoc analysis without affecting workspace packaging.
