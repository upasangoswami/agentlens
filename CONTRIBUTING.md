# Contributing to AgentLens

Thank you for your interest in contributing! This project is designed as an internship learning experience and welcomes improvements from the community.

## Getting Started

1. Fork the repository and clone your fork.
2. Create a virtual environment with Python 3.11+.
3. Install in editable mode with dev dependencies:
   ```bash
   uv pip install -e ".[dev]"
   ```
4. Run the test suite: `pytest`
5. Run the linter: `ruff check src tests examples`

## Development Workflow

- Create a feature branch from `main`.
- Write tests for new behavior.
- Keep changes focused — one logical change per PR.
- Update documentation when adding user-facing features.
- Ensure CI passes before requesting review.

## Code Style

- Follow existing patterns in the codebase.
- Use type hints on public functions.
- Run `ruff check` before committing.
- Prefer clear names over abbreviations.

## Testing Guidelines

- Unit tests for deterministic logic (profilers, tools).
- Property-based tests (Hypothesis) for data invariants.
- Mark integration tests that call live LLMs with `@pytest.mark.integration`.

## Pull Request Process

1. Describe what changed and why.
2. Link related issues if applicable.
3. Include test plan steps.
4. Wait for mentor/reviewer approval before merging.

## Questions?

Open a GitHub issue or ask in your mentor sync.
