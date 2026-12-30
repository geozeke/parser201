# parser201

This Python 3.10+ library extracts fields from a single Apache access
log line into attributes of a `LogParser` instance.

- `src/parser201/classes.py` defines `LogParser`, `FMT`, and `TZ`.
- `src/parser201/__init__.py` exports them for public imports such as
  `from parser201 import LogParser`.
- `tests/` contains pytest tests for individual fields and edge cases.

## Working here

- Read `README.md`, `pyproject.toml`, and relevant files under `src/`
  first. Search with `rg` and use `just` or `uv` for common tasks.
- Never traverse, modify, or rely on `.venv/`. Skip caches and generated
  state such as `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`,
  `__pycache__/`, and `.cache/` unless explicitly required.
- Keep Codex settings in `.codex/config.toml`. Never create a root
  `config.toml`.
- Prefer `pathlib.Path` over raw path strings where practical. Use
  lowercase snake_case variable names and strict NumPy-style docstrings
  for modules, classes, and functions.
- Prefer `if value:` and `if not value:` over explicit empty or `None`
  comparisons when equivalent.
- Wrap Markdown prose at 72 characters where practical. Preserve links,
  code spans, tables, and other formatting.
- Keep documentation and metadata consistent with changes. Check
  `README.md`, `AGENTS.md`, `pyproject.toml`, any `instructions/` and
  `todo/` documents, argparse messages, docstrings, and comments.
- When reviewing or editing `.gitignore`, check
  `git config --global core.excludesfile` and account for global excludes.

## Verification

Use tools installed outside `.venv/`. Run `just test` for pytest and
`ruff check --no-cache src tests` for every Python change or addition.
