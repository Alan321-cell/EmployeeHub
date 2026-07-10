# EmployeeHub — Employee Management System
## Project Report

### 1. Abstract

EmployeeHub is a web-based Employee Management System developed using Python and Django. It is designed to help an organization maintain employee information in a centralized and organized manner. The system starts with a secure login page and provides an authenticated dashboard after successful login. An authorized user can manage employee profiles, departments, attendance records, leave requests, and workforce reports.

The system reduces dependency on paper records and separate spreadsheets. It supports CRUD operations, input validation, search and filtering, leave approval, CSV reporting, and password management. SQLite is used as the database so that the application can be installed and demonstrated easily.

### 2. Problem Statement

Many small organizations manage employee information manually. Manual processes make it difficult to find records quickly, update information, track attendance, and process leave applications. They can also lead to duplicate, outdated, or misplaced data. A centralized employee management application can solve these problems by storing records in a structured database and providing a simple interface for authorized staff.

### 3. Objectives

- To provide secure authentication for system users.
- To store employee information in a centralized database.
- To perform create, read, update, and delete operations on employee records.
- To organize employees by department and designation.
- To record daily attendance.
- To submit and process leave requests.
- To provide useful workforce summaries and CSV export.
- To make the system responsive and easy to use.

### 4. Scope

The system is suitable for a small or medium-sized organization. The current version includes administrator/staff authentication, employee management, departments, attendance, leave management, reports, profile settings, and a Django admin panel. Payroll calculation, biometric integration, email notifications, and multi-company support are outside the current scope and can be added in future versions.

### 5. Functional Requirements

1. The application must show a login page before protected content.
2. The system must validate username and password.
3. Authenticated users must be able to view the dashboard.
4. Users must be able to add employee records.
5. Users must be able to view employee records in a table.
6. Users must be able to search and filter employees.
7. Users must be able to edit and delete employee records.
8. Users must be able to create and manage departments.
9. Users must be able to record attendance once per employee per day.
10. Users must be able to submit and approve/reject leave requests.
11. Users must be able to view reports and export employee data as CSV.
12. Users must be able to update their profile and password.
13. Users must be able to log out securely.

### 6. Non-Functional Requirements

- **Usability:** The interface uses clear navigation, forms, buttons, tables, and status badges.
- **Security:** Protected pages require authentication and forms use CSRF protection.
- **Performance:** Database indexes and query filtering are used for common employee fields.
- **Reliability:** Model validation and a unique database constraint prevent duplicate daily attendance.
- **Maintainability:** The project separates models, forms, views, URLs, templates, and static assets.
- **Portability:** SQLite and a requirements file make the system easy to install on another computer.
- **Responsiveness:** The layout adapts to desktop, tablet, and mobile screen sizes.

### 7. Modules

#### 7.1 Authentication Module

The authentication module provides login, logout, profile editing, and password change functionality using Django's built-in authentication framework.

#### 7.2 Dashboard Module

The dashboard displays total employees, active employees, departments, pending leaves, attendance for the day, recent employees, and department distribution.

#### 7.3 Employee Module

This is the main module. It stores personal information, contact details, employment details, salary, status, emergency contact, and notes. It supports employee creation, profile viewing, editing, deletion, search, status filtering, and department filtering.

#### 7.4 Department Module

Departments can be created, edited, searched, and deleted when no employee is assigned to them. Each department displays its employee count.

#### 7.5 Attendance Module

The attendance module stores employee, date, status, check-in time, check-out time, and remarks. The database ensures that an employee cannot receive two attendance records for the same date.

#### 7.6 Leave Module

Staff can submit leave requests with a type, date range, and reason. Requests initially have a Pending status. An authorized user can approve or reject each request.

#### 7.7 Reports Module

The reports page displays total salary, active and inactive headcount, department distribution, and a complete employee report. The report can be exported as a CSV file.

### 8. Database Design

#### User Table

Django's built-in user table stores username, password, name, email, staff status, and administrator status.

#### Department Table

- `id`: Primary key
- `name`: Unique department name
- `description`: Department description
- `created_at`: Creation timestamp

#### Employee Table

- `id`: Primary key
- `employee_id`: Unique employee identifier
- `first_name`, `last_name`: Employee name
- `email`: Unique email address
- `phone`: Contact number
- `gender`, `date_of_birth`, `address`: Personal information
- `department_id`: Foreign key to Department
- `designation`: Job title
- `joining_date`: Date of joining
- `employment_type`: Full-time, part-time, contract, or intern
- `salary`: Monthly salary
- `manager`: Reporting manager
- `status`: Active, inactive, or on leave
- `emergency_name`, `emergency_phone`: Emergency contact
- `notes`: Additional information
- `created_at`, `updated_at`: Audit timestamps

#### Attendance Table

- `id`: Primary key
- `employee_id`: Foreign key to Employee
- `date`: Attendance date
- `status`: Present, absent, late, or half day
- `check_in`, `check_out`: Working hours
- `remarks`: Optional note

A unique constraint is applied to `employee_id` and `date`.

#### LeaveRequest Table

- `id`: Primary key
- `employee_id`: Foreign key to Employee
- `leave_type`: Type of leave
- `start_date`, `end_date`: Leave period
- `reason`: Reason for application
- `status`: Pending, approved, or rejected
- `applied_on`: Application timestamp
- `approved_by`: User who made the decision
- `decision_note`: Optional decision note

### 9. System Flow

```text
User opens application
        ↓
Login page validates credentials
        ↓
Dashboard displays organization summary
        ↓
User selects a module from navigation
        ↓
User performs an authorized operation
        ↓
Data is validated and saved to SQLite
        ↓
Success message and updated records are displayed
        ↓
User logs out
```

### 10. Test Cases

| Test Case | Input/Action | Expected Result |
|---|---|---|
| Login with valid details | Username `admin`, valid password | Dashboard opens |
| Login with invalid details | Incorrect password | Error message appears |
| Empty employee form | Submit without required fields | Validation errors appear |
| Add employee | Enter valid employee data | Employee is created with an ID |
| Duplicate email | Use an existing employee email | Form rejects the duplicate |
| Search employee | Enter name or ID | Matching records are displayed |
| Filter employees | Select department/status | Filtered employees are displayed |
| Edit employee | Change designation or phone | Updated details are saved |
| Delete employee | Confirm deletion | Employee and related records are removed |
| Duplicate attendance | Record same employee/date twice | Duplicate is rejected |
| Leave request | Enter valid date range | Pending request is created |
| Invalid leave dates | End date before start date | Validation error appears |
| Approve leave | Select Approve | Request becomes Approved |
| CSV report | Click Export CSV | CSV download begins |
| Logout | Click Sign out | User returns to login page |

### 11. Advantages

- Easy to use and understand.
- Saves time compared with manual records.
- Centralizes important employee information.
- Provides fast search and filtering.
- Reduces duplicate attendance records.
- Makes leave processing more organized.
- Includes a ready-to-use administrator panel.
- Can be extended for real organizational use.

### 12. Future Enhancements

- Multiple role permissions for administrator, HR manager, and employee.
- Employee self-service login and profile access.
- Payroll and payslip generation.
- Email or SMS notifications for leave decisions.
- Advanced charts and PDF reports.
- Profile photo upload.
- Cloud deployment with PostgreSQL.
- Biometric or RFID attendance integration.
- Audit log for all important changes.

### 13. Conclusion

EmployeeHub provides a complete foundation for managing employee data through a secure and structured web application. It meets the core requirements of an Employee Management System by combining authentication, employee CRUD operations, departments, attendance, leave workflow, and reports. The modular Django architecture makes the project suitable for academic submission and straightforward to expand in the future.
