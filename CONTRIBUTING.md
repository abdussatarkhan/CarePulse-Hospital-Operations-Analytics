# Contributing

Thank you for taking the time to contribute to this repository!

## Development Workflow

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Run the test suite locally before opening a pull request:
   ```bash
   pytest tests/ -v
   ```
3. Run a syntax & static check:
   ```bash
   python -m compileall -q .
   ```

## Pull Request Guidelines

- Keep changes focused and well-documented.
- Add or update `pytest` coverage under `tests/` for any new analytics metrics, data generators, or SQL schema changes.
- Verify all CI checks pass before requesting review.
