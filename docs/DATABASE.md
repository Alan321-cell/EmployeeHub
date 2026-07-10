# Database Guide

## Migration-Based Setup

The source of truth for the Django database is the migration file in `core/migrations/0001_initial.py`.

```bash
python manage.py migrate
```

The following command creates realistic departments, employees, attendance records, leave requests, and the demo administrator:

```bash
python manage.py seed_demo
```

## SQL Reference Files

- [`database/schema.sql`](../database/schema.sql) contains the application table definitions for SQLite.
- [`database/sample_data.sql`](../database/sample_data.sql) contains standalone sample domain records.

These SQL files are provided for documentation, database coursework, and manual inspection. For normal Django operation, use migrations and the management command rather than manually editing tables.

## Main Tables

| Table | Purpose |
|---|---|
| `core_department` | Organization departments |
| `core_employee` | Employee master records |
| `core_attendance` | One attendance record per employee per date |
| `core_leaverequest` | Leave applications and decisions |
| Django auth tables | Users, sessions, permissions, and admin logs |

## Constraints and Indexes

- Department names are unique.
- Employee IDs and email addresses are unique.
- Attendance has a unique `(employee_id, date)` constraint.
- Employee status, joining date, and department fields are indexed.
- Employee deletion cascades to attendance and leave records.
- Department deletion is set to `NULL` on employees at the model layer; the UI prevents deletion when employees are assigned.
