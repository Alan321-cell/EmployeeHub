# Installation Guide

This guide explains how to run EmployeeHub locally, with Docker, and with PostgreSQL.

## Requirements

- Python 3.10 or newer
- Git
- pip
- Optional: Docker Desktop and Docker Compose

## Local SQLite Installation

SQLite is the default database and is the easiest option for development or academic demonstration.

```bash
git clone https://github.com/your-account/employee-management-system.git
cd employee-management-system

python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements-dev.txt
cp .env.example .env
# Windows CMD: copy .env.example .env

python manage.py check
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Demo Account

The seed command creates:

```text
Username: admin
Password: admin123
```

Change this password before using the application with any real data.

## Docker Compose Installation

Docker Compose starts the Django web service and PostgreSQL database together:

```bash
cp .env.example .env
docker compose up --build
```

Open `http://127.0.0.1:8000/`. The compose command runs migrations and seeds demo data automatically.

To stop the services:

```bash
docker compose down
```

To remove the PostgreSQL volume as well:

```bash
docker compose down -v
```

## PostgreSQL Without Docker

Set a PostgreSQL connection string in `.env`:

```env
DATABASE_URL=postgresql://employeehub:your-password@localhost:5432/employeehub
```

Create the database, install dependencies, and run migrations:

```bash
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

## Production Checklist

- Set `DJANGO_DEBUG=False`.
- Set a long, randomly generated `DJANGO_SECRET_KEY`.
- Set `DJANGO_ALLOWED_HOSTS` to the real host names.
- Use PostgreSQL or another managed production database.
- Run `python manage.py collectstatic --noinput`.
- Serve the project with Gunicorn behind HTTPS and a reverse proxy.
- Configure backups, monitoring, log retention, and a secure secret store.
- Do not use the demo password or demo records in production.
