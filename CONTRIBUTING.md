# Contributing to noutils

## Local Development

```bash
uv sync --dev
uv run pytest -q
uv run pre-commit run --all-files
```

## Release Workflow

Treat releases as contract points for downstream repos.

1. Run quality checks:
   `uv run pytest -q` and `uv run pre-commit run --all-files`.
2. Bump version in `pyproject.toml`.
3. Update README examples if behavior changed.
4. Create a tag (for example `v0.2.0`) and publish release notes.
5. Consumers pin that tag in `.pre-commit-config.yaml`.
