from datetime import date, timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Attendance, Department, Employee, LeaveRequest


class EmployeeManagementTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testadmin",
            password="strong-test-password",
            is_staff=True,
        )
        self.department = Department.objects.create(name="Testing", description="Test department")
        self.client.login(username="testadmin", password="strong-test-password")

    def employee_data(self, **overrides):
        data = {
            "employee_id": "",
            "first_name": "Test",
            "last_name": "Employee",
            "email": "test.employee@example.com",
            "phone": "9999999999",
            "gender": "Other",
            "date_of_birth": "2000-01-01",
            "address": "Test address",
            "department": self.department.pk,
            "designation": "Tester",
            "joining_date": date.today(),
            "employment_type": "Full-time",
            "salary": "50000",
            "manager": "",
            "status": "Active",
            "emergency_name": "",
            "emergency_phone": "",
            "notes": "",
        }
        data.update(overrides)
        return data

    def test_login_redirects_to_dashboard(self):
        self.client.logout()
        response = self.client.post(reverse("login"), {"username": "testadmin", "password": "strong-test-password"})
        self.assertRedirects(response, reverse("dashboard"))

    def test_employee_is_created_with_automatic_id(self):
        response = self.client.post(reverse("employee_create"), self.employee_data())
        self.assertEqual(response.status_code, 302)
        employee = Employee.objects.get(email="test.employee@example.com")
        self.assertEqual(employee.employee_id, "EMP001")
        self.assertEqual(employee.department, self.department)

    def test_employee_search(self):
        Employee.objects.create(
            first_name="Searchable",
            last_name="Person",
            email="search@example.com",
            phone="8888888888",
            designation="Analyst",
            department=self.department,
        )
        response = self.client.get(reverse("employee_list"), {"q": "Searchable"})
        self.assertContains(response, "Searchable Person")

    def test_duplicate_attendance_is_rejected(self):
        employee = Employee.objects.create(
            first_name="Attendance",
            last_name="Person",
            email="attendance@example.com",
            phone="7777777777",
            designation="Staff",
            department=self.department,
        )
        Attendance.objects.create(employee=employee, date=date.today(), status="Present")
        response = self.client.post(
            reverse("attendance_create"),
            {
                "employee": employee.pk,
                "date": date.today(),
                "status": "Present",
                "check_in": "09:00",
                "check_out": "17:00",
                "remarks": "",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "already exists")
        self.assertEqual(Attendance.objects.filter(employee=employee, date=date.today()).count(), 1)

    def test_invalid_leave_date_range_is_rejected(self):
        employee = Employee.objects.create(
            first_name="Leave",
            last_name="Person",
            email="leave@example.com",
            phone="6666666666",
            designation="Staff",
            department=self.department,
        )
        response = self.client.post(
            reverse("leave_create"),
            {
                "employee": employee.pk,
                "leave_type": "Casual Leave",
                "start_date": date.today() + timedelta(days=2),
                "end_date": date.today(),
                "reason": "Invalid test",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "End date cannot be earlier")
        self.assertFalse(LeaveRequest.objects.exists())

    def test_report_csv_is_available(self):
        response = self.client.get(reverse("reports"), {"format": "csv"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/csv")
        self.assertIn("Employee ID", response.content.decode())
