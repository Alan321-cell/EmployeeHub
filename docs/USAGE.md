# Usage Guide

## Authentication

When the application is opened, unauthenticated users see the login page. Enter a valid username and password. Protected pages redirect unauthenticated users back to login.

Use **Sign out** in the sidebar to terminate the session.

## Dashboard

The dashboard contains:

- Total employee count
- Active employee count
- Department count
- Pending leave count
- Recent employee records
- Department distribution
- Quick links for attendance, leave requests, and reports

## Employee Management

Open **Employees** in the sidebar.

### Add an Employee

1. Select **Add employee**.
2. Enter personal and contact information.
3. Enter department, designation, joining date, employment type, salary, and status.
4. Add emergency contact information if available.
5. Select **Save Employee**.

Employee IDs are generated automatically if the ID field is left blank. Manually supplied IDs must begin with `EMP`.

### Search and Filter

Use the search field to search by employee ID, name, email, or designation. Filter by department and employment status. Select **Clear** to remove filters.

### View, Edit, or Delete

- Select an employee name to view the complete profile.
- Select the edit icon to update information.
- Select the delete icon to open a confirmation screen.
- Deleting an employee also deletes related attendance and leave records because those records belong to the employee.

## Departments

Use **Departments** to create and maintain organizational teams. A department with assigned employees cannot be deleted, which prevents accidental loss of department relationships.

## Attendance

1. Open **Attendance**.
2. Select **Record attendance**.
3. Select an active employee, date, status, and optional check-in/check-out times.
4. Save the record.

The system allows only one attendance record for an employee on a given date.

## Leave Requests

1. Open **Leave Requests**.
2. Select **New leave request**.
3. Select an active employee, leave type, start date, end date, and reason.
4. Submit the request. It starts as **Pending**.
5. Select **Approve** or **Reject** from the request table.

The end date cannot be earlier than the start date.

## Reports

The Reports page displays salary totals, active/inactive counts, department distribution, and employee records. Select **Export CSV** to download a spreadsheet-compatible employee report.

## Django Admin

Open `/admin/` to access advanced model administration. The seeded account is a superuser, so it can manage users and all EmployeeHub models.

## Account Settings

Open **My Profile** to update the authenticated user's name and email. Use **Change password** to update the password without ending the current session.
