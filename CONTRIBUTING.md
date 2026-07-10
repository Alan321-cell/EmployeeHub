# Contributing to EmployeeHub

Thank you for your interest in improving EmployeeHub. Contributions, bug reports, documentation improvements, and feature ideas are welcome.

## Code of Conduct

Please read and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). We expect all contributors to communicate respectfully and constructively.

## Before You Start

1. Search the existing issues to avoid duplicate work.
2. For a significant feature, open an issue first so the design can be discussed.
3. Never commit passwords, API keys, `.env` files, database dumps, or private employee data.

## Development Setup

Open the repository from its GitHub URL and create a local working copy:

```bash
git clone YOUR_REPOSITORY_URL
cd employee-management-system
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements-dev.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_demo
```

## Branches and Commits

- Create a focused branch from `main`, for example `feat/employee-export` or `fix/leave-validation`.
- Keep commits small and descriptive.
- Follow the examples in [COMMITS.md](COMMITS.md).
- Do not mix formatting-only changes with feature work.

## Code Standards

- Follow PEP 8 and use meaningful names.
- Keep business logic in reusable functions or model/form methods.
- Use Django forms for validation and Django ORM queries instead of raw SQL in views.
- Add or update tests for behavior changes.
- Update documentation when a feature changes user behavior.
- Run formatting, linting, checks, and tests before opening a pull request:

```bash
ruff format .
ruff check .
python manage.py check
python manage.py test
```

## Pull Requests

A pull request should:

- Explain what changed and why.
- Link the related issue, if one exists.
- Include tests or explain why tests are not applicable.
- Include screenshots for visible UI changes.
- Confirm that secrets and private data are not included.
- Keep the scope focused.

Maintainers may request changes before merging. Thank you for helping keep the project reliable and welcoming.
