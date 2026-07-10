# Architecture Overview

## Application Style

EmployeeHub is a server-rendered Django web application. Django handles routing, authentication, form validation, ORM access, template rendering, static files, and the admin panel. The browser receives HTML, CSS, and lightweight JavaScript; no frontend build system is required.

## Layers

```text
Browser
  ↓
Django URL configuration
  ↓
Authenticated views
  ↓
Forms and model validation
  ↓
Django ORM
  ↓
SQLite or PostgreSQL
```

### `config/`

Project-level Django configuration, settings, WSGI/ASGI entry points, and root URL routing.

### `core/`

The main domain application. It contains models, forms, views, URLs, admin registrations, template filters, migrations, tests, and the demo-data command.

### `templates/`

Server-rendered HTML templates. `base.html` provides the authenticated shell and navigation; page templates extend it.

### `static/`

Version-controlled CSS and JavaScript assets. WhiteNoise serves collected assets in a simple production deployment.

### `database/`

Portable SQL reference files for the application tables and sample domain records. Normal application setup uses Django migrations and the `seed_demo` command.

### `docs/`

Installation, usage, database, architecture, and screenshot documentation.

## Security Boundaries

- Login is provided by Django's authentication framework.
- Protected views use `login_required`.
- State-changing forms include CSRF tokens.
- Passwords are hashed by Django and are never stored in plain text.
- Production security settings are enabled when `DJANGO_DEBUG=False`.
- Secrets are read from environment variables and excluded from Git.

## Data Relationships

```text
Department 1 ─────── * Employee
Employee   1 ─────── * Attendance
Employee   1 ─────── * LeaveRequest
User       1 ─────── * LeaveRequest (approved_by)
```

## Design Decisions

- SQLite is the default to keep local setup simple.
- PostgreSQL is supported through `DATABASE_URL` for production-like deployments.
- Employee records are kept separate from Django login users so an organization can manage staff records without creating application credentials for every employee.
- Employee deletion is explicit and confirmed. Department deletion is blocked when employees are assigned.
