# Installation Guide

The detailed installation guide is maintained in [`docs/INSTALLATION.md`](docs/INSTALLATION.md). This root-level file is provided for users who expect a quick link from the repository root.

## Fastest Local Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open `http://127.0.0.1:8000/` and sign in with `admin` / `admin123`.
