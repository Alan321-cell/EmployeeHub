# EmployeeHub

### Employee Management System built with Django

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Database](https://img.shields.io/badge/Database-SQLite%20%7C%20PostgreSQL-336791)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Responsive](https://img.shields.io/badge/UI-Responsive-536DFE)](docs/USAGE.md)

EmployeeHub is a professional, open-source Employee Management System for administrators and HR teams. It starts with a secure login page and provides a responsive dashboard for managing employee records, departments, attendance, leave requests, and workforce reports.

The project is designed to be easy to run for a college demonstration, while also following the structure and engineering practices expected from a portfolio-quality GitHub repository.

---

## Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Screenshots](#screenshots)
- [Quick Start](#quick-start)
- [Demo Credentials](#demo-credentials)
- [Usage](#usage)
- [Database Setup](#database-setup)
- [Folder Structure](#folder-structure)
- [Testing and Code Quality](#testing-and-code-quality)
- [Docker](#docker)
- [Future Improvements](#future-improvements)
- [Documentation](#documentation)
- [Credits](#credits)
- [Author](#author)
- [Contributing](#contributing)
- [Security](#security)
- [License](#license)

## Project Overview

EmployeeHub replaces scattered spreadsheets and paper records with a centralized web application. An authenticated administrator can maintain employee information, organize staff by department, record daily attendance, process leave applications, and export reports for further analysis.

### Goals

- Provide a clear login-first user experience.
- Make employee CRUD operations simple and reliable.
- Protect application pages with authentication and CSRF protection.
- Validate important business rules at both form and database level.
- Provide a responsive interface that works on desktop, tablet, and mobile devices.
- Keep the codebase modular, documented, tested, and easy to extend.

## Features

### Authentication and Account Management

- Login page as the first screen.
- Django session authentication.
- Passwords stored using Django's secure password hashing.
- Logout functionality.
- Profile editing and password change.
- Protected pages using `login_required`.

### Employee Management

- Add a new employee through a validated form.
- Automatically generate employee IDs such as `EMP001`.
- View complete employee profiles.
- Update employee information.
- Delete employees with confirmation.
- Search by employee ID, name, email, or designation.
- Filter by department and status.
- Manage personal details, employment details, salary, and emergency contact information.

### Organization Operations

- Create, update, search, and delete departments.
- Prevent deletion of departments that still have assigned employees.
- Record attendance with status, check-in time, check-out time, and remarks.
- Prevent duplicate attendance for the same employee and date.
- Submit, approve, and reject leave requests.
- Validate leave date ranges.

### Dashboard and Reports

- Employee, department, attendance, and pending-leave summary cards.
- Recently added employee list.
- Department workforce distribution.
- Monthly salary total.
- Active and inactive staff summary.
- CSV export of employee data.
- Django admin panel for advanced administration.

### Repository and Engineering Quality

- MIT license and contribution guidelines.
- Security policy and Code of Conduct.
- GitHub Actions CI workflow.
- Dependabot configuration.
- Issue forms and pull-request template.
- Environment variable example.
- Docker Compose setup with PostgreSQL.
- Django tests covering the main workflows.
- SQL schema and sample data reference files.

## Technologies Used

| Area | Technology |
|---|---|
| Backend | Python 3.10+, Django 5.2 |
| Frontend | Django Templates, HTML5, CSS3, JavaScript |
| Database | SQLite for development, PostgreSQL for deployment |
| Authentication | Django Authentication Framework |
| Static files | WhiteNoise |
| Production server | Gunicorn |
| Testing | Django TestCase |
| Quality | Ruff, GitHub Actions |
| Deployment | Docker and Docker Compose |

## Screenshots

The repository includes safe placeholder SVGs in [`docs/screenshots/`](docs/screenshots/) so the documentation has stable image paths without exposing real employee data. Replace them with screenshots from your own local run before publishing a visual portfolio page.

### Login Page

![EmployeeHub login page](docs/screenshots/login.svg)

### Dashboard

![EmployeeHub dashboard](docs/screenshots/dashboard.svg)

### Employee Directory

![EmployeeHub employee directory](docs/screenshots/employees.svg)

### Add Employee Form

![EmployeeHub employee form](docs/screenshots/employee-form.svg)

### Reports

![EmployeeHub reports](docs/screenshots/reports.svg)

## Quick Start

### Requirements

- Python 3.10 or newer
- pip
- Git
- Optional: Docker Desktop for the container setup

### Local Installation

```bash
# Clone the repository using the URL of your GitHub repository
cd employee-management-system

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1

# Install application and development dependencies
python -m pip install --upgrade pip
pip install -r requirements-dev.txt

# Create local configuration
cp .env.example .env
# Windows CMD: copy .env.example .env

# Create database tables and demo records
python manage.py migrate
python manage.py seed_demo

# Start the development server
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

For a complete setup guide, see [`docs/INSTALLATION.md`](docs/INSTALLATION.md).

## Demo Credentials

The `seed_demo` command creates a development administrator account:

```text
Username: admin
Password: admin123
```

It also creates departments, 12 employee records, attendance entries, and leave requests. This account and data are for local demonstration only. Change the password before using the application with any real data.

## Usage

1. Open the application. The login page is displayed first.
2. Sign in with the demo credentials or an administrator account you created.
3. Use the dashboard cards and sidebar navigation to access each module.
4. Open **Employees** to add, search, view, update, or delete records.
5. Open **Departments** to maintain the organization structure.
6. Open **Attendance** to record one daily entry per active employee.
7. Open **Leave Requests** to submit and approve or reject applications.
8. Open **Reports** to review totals or export employee data as CSV.
9. Use **My Profile** to update the account or change its password.
10. Use **Sign out** when finished.

See [`docs/USAGE.md`](docs/USAGE.md) for a complete walkthrough.

## Database Setup

Django migrations are the source of truth for the application schema:

```bash
python manage.py migrate
```

The idempotent demo-data command creates a complete local dataset:

```bash
python manage.py seed_demo
```

The repository also includes:

- [`database/schema.sql`](database/schema.sql) — SQLite application schema reference.
- [`database/sample_data.sql`](database/sample_data.sql) — standalone sample domain records.
- [`docs/DATABASE.md`](docs/DATABASE.md) — relationships, constraints, and migration guidance.

To use PostgreSQL, set `DATABASE_URL` in `.env`:

```env
DATABASE_URL=postgresql://employeehub:password@localhost:5432/employeehub
```

## Folder Structure

```text
employee-management-system/
├── .github/
│   ├── ISSUE_TEMPLATE/          # Bug and feature issue forms
│   ├── workflows/ci.yml         # GitHub Actions checks
│   ├── dependabot.yml
│   └── pull_request_template.md
├── config/                      # Django project settings and entry points
├── core/                        # Main EmployeeHub application
│   ├── management/commands/     # seed_demo management command
│   ├── migrations/              # Database migrations
│   ├── templatetags/            # Reusable template filters
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── database/                    # SQL schema and sample data references
├── docs/                        # Installation, usage, architecture, and screenshots
├── static/                     # CSS and JavaScript assets
├── templates/                  # Django HTML templates
├── .dockerignore
├── .env.example
├── .gitignore
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── COMMITS.md
├── CONTRIBUTING.md
├── Dockerfile
├── INSTALLATION.md
├── LICENSE
├── Makefile
├── PROJECT_REPORT.md
├── README.md
├── SECURITY.md
├── USAGE.md
├── docker-compose.yml
├── manage.py
├── pyproject.toml
├── requirements-dev.txt
└── requirements.txt
```

## Testing and Code Quality

Run the Django system check and test suite:

```bash
python manage.py check
python manage.py test
```

Run linting and formatting:

```bash
ruff check .
ruff format .
```

Or use the Makefile:

```bash
make install
make check
```

The CI workflow runs checks on Python 3.10, 3.11, 3.12, and 3.13 for every push to the main branch and every pull request.

## Docker

Start the complete PostgreSQL-backed development environment:

```bash
cp .env.example .env
docker compose up --build
```

The application is available at **http://127.0.0.1:8000/**. Stop it with:

```bash
docker compose down
```

The Docker setup is intended for development and demonstration. Review the production checklist in [`docs/INSTALLATION.md`](docs/INSTALLATION.md) before deploying publicly.

## Future Improvements

- Role-based permissions for administrators, HR managers, and employees.
- Employee self-service accounts.
- Profile photo upload and document management.
- Payroll and payslip generation.
- PDF report generation.
- Email notifications for leave decisions.
- Advanced charts and department analytics.
- Biometric or RFID attendance integration.
- Audit log for sensitive changes.
- Cloud deployment with managed PostgreSQL, backups, and monitoring.

## Documentation

- [Installation Guide](docs/INSTALLATION.md)
- [Usage Guide](docs/USAGE.md)
- [Project Overview](docs/PROJECT_OVERVIEW.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Database Guide](docs/DATABASE.md)
- [Project Report](PROJECT_REPORT.md)
- [Contributing](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [Suggested Commit History](COMMITS.md)

## Credits

- Built with [Python](https://www.python.org/) and [Django](https://www.djangoproject.com/).
- Icons and visual styling are implemented with local HTML, CSS, and JavaScript so the application does not depend on a third-party CDN.
- The Code of Conduct is adapted from the [Contributor Covenant](https://www.contributor-covenant.org/version/2/1/code-of-conduct/).
- Badges are provided by [Shields.io](https://shields.io/).

## Author


**Alan Pramod**

EmployeeHub was developed by Alan Pramod as a portfolio and final-year college project.

- GitHub: [Alan Pramod](https://github.com/Alan321-cell)

For questions, suggestions, or bug reports, please open a GitHub issue with a clear description and reproducible steps.

Please do not include passwords, API keys, private employee information, or other sensitive data in public issues.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. All contributors are expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Security

Please report vulnerabilities privately according to [SECURITY.md](SECURITY.md). Never publish credentials or private employee information in a public issue.

## License

EmployeeHub is released under the [MIT License](LICENSE).
