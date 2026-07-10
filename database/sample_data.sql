-- EmployeeHub sample domain data.
-- Run `python manage.py migrate && python manage.py seed_demo` for the
-- supported, idempotent demo setup. This SQL is provided as a readable
-- reference and should be run only against an empty application schema.

PRAGMA foreign_keys = ON;

INSERT INTO core_department (name, description, created_at) VALUES
    ('Engineering', 'Builds and maintains the organization products and technology.', CURRENT_TIMESTAMP),
    ('Human Resources', 'Supports people, culture, hiring, and employee development.', CURRENT_TIMESTAMP),
    ('Finance', 'Manages budgeting, accounting, payroll, and financial planning.', CURRENT_TIMESTAMP),
    ('Marketing', 'Leads brand communication, campaigns, and market growth.', CURRENT_TIMESTAMP),
    ('Operations', 'Coordinates the day-to-day processes that keep the organization running.', CURRENT_TIMESTAMP);

INSERT INTO core_employee (
    employee_id, first_name, last_name, email, phone, gender, address,
    designation, joining_date, employment_type, salary, manager, status,
    emergency_name, emergency_phone, notes, created_at, updated_at, department_id
) VALUES
    ('EMP001', 'Aarav', 'Sharma', 'aarav.sharma@example.com', '9876543201', 'Male',
     'Bhopal, Madhya Pradesh, India', 'Senior Python Developer', '2024-01-15', 'Full-time',
     85000, 'System Administrator', 'Active', 'Family Contact', '9899000001', '', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP,
     (SELECT id FROM core_department WHERE name = 'Engineering')),
    ('EMP002', 'Ananya', 'Verma', 'ananya.verma@example.com', '9876543202', 'Female',
     'Bhopal, Madhya Pradesh, India', 'HR Manager', '2023-09-20', 'Full-time',
     72000, 'System Administrator', 'Active', 'Family Contact', '9899000002', '', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP,
     (SELECT id FROM core_department WHERE name = 'Human Resources')),
    ('EMP003', 'Rohan', 'Patel', 'rohan.patel@example.com', '9876543203', 'Male',
     'Bhopal, Madhya Pradesh, India', 'Financial Analyst', '2024-05-10', 'Full-time',
     61000, 'System Administrator', 'Active', 'Family Contact', '9899000003', '', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP,
     (SELECT id FROM core_department WHERE name = 'Finance')),
    ('EMP004', 'Ishita', 'Mehta', 'ishita.mehta@example.com', '9876543204', 'Female',
     'Bhopal, Madhya Pradesh, India', 'Marketing Executive', '2024-03-05', 'Full-time',
     52000, 'System Administrator', 'Active', 'Family Contact', '9899000004', '', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP,
     (SELECT id FROM core_department WHERE name = 'Marketing')),
    ('EMP005', 'Vivaan', 'Joshi', 'vivaan.joshi@example.com', '9876543205', 'Male',
     'Bhopal, Madhya Pradesh, India', 'Frontend Developer', '2024-07-01', 'Full-time',
     68000, 'System Administrator', 'Active', 'Family Contact', '9899000005', '', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP,
     (SELECT id FROM core_department WHERE name = 'Engineering'));

INSERT INTO core_attendance (employee_id, date, status, check_in, check_out, remarks, created_at) VALUES
    ((SELECT id FROM core_employee WHERE employee_id = 'EMP001'), '2026-07-10', 'Present', '09:00', '17:30', 'Sample record', CURRENT_TIMESTAMP),
    ((SELECT id FROM core_employee WHERE employee_id = 'EMP002'), '2026-07-10', 'Present', '09:12', '17:30', 'Sample record', CURRENT_TIMESTAMP),
    ((SELECT id FROM core_employee WHERE employee_id = 'EMP003'), '2026-07-10', 'Late', '10:05', '17:30', 'Sample record', CURRENT_TIMESTAMP);

INSERT INTO core_leaverequest (
    employee_id, leave_type, start_date, end_date, reason, status, applied_on, decision_note, approved_by_id
) VALUES
    ((SELECT id FROM core_employee WHERE employee_id = 'EMP004'), 'Casual Leave', '2026-07-21', '2026-07-23', 'Personal work', 'Pending', CURRENT_TIMESTAMP, '', NULL),
    ((SELECT id FROM core_employee WHERE employee_id = 'EMP002'), 'Sick Leave', '2026-06-15', '2026-06-17', 'Medical appointment', 'Approved', CURRENT_TIMESTAMP, 'Approved for sample data', NULL);
