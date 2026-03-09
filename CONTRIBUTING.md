# Contributing to Contract Entity Extractor

## Project Status

This is a personal project maintained solely by PerryLink. External contributions are welcome but not actively solicited. The project is maintained in the author's spare time, so response times may vary.

---

## Reporting Issues

Before opening a new issue, please check the [existing issues](https://github.com/PerryLink/contract-entity-extractor/issues) to avoid duplicates.

When filing an issue, please include:

- A clear and descriptive title
- Steps to reproduce the problem
- Expected behavior vs. actual behavior
- Your Python version and operating system
- Any relevant PDF samples (anonymized before sharing)

---

## Development Setup

**Prerequisites:**

- Python >= 3.9
- [Poetry](https://python-poetry.org/)

**Setup steps:**

1. Clone the repository:

```bash
git clone https://github.com/PerryLink/contract-entity-extractor.git
cd contract-entity-extractor
```

2. Install dependencies:

```bash
poetry install
```

3. Run the tests to verify the setup:

```bash
poetry run pytest
```

---

## Code Style

This project follows [PEP 8](https://peps.python.org/pep-0008/), enforced via Black and Ruff.

- **Formatter:** Black (line length 100)
- **Linter:** Ruff (line length 100)

Before committing, run:

```bash
poetry run black .
poetry run ruff check . --fix
```

---

## Submitting a Pull Request

1. Fork the repository and create a feature branch from `main`:

```bash
git checkout -b feat/your-feature-name
```

2. Follow the code style guidelines described above.
3. Add or update tests to cover your changes.
4. Ensure all tests pass:

```bash
poetry run pytest --cov
```

5. Open a pull request and include:
   - A clear description of what was changed and why
   - A reference to any related issue (e.g., `Fixes #42`)

---

## Contact

For questions that are not suitable for a public issue, you can reach the maintainer by email: novelnexusai@outlook.com
