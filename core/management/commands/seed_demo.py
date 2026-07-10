from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from core.models import Attendance, Department, Employee, LeaveRequest


class Command(BaseCommand):
    help = "Create a ready-to-use administrator account and realistic demo data."

    def handle(self, *args, **options):
        User = get_user_model()
        admin, created = User.objects.get_or_create(
            username="admin",
            defaults={
                "first_name": "System",
                "last_name": "Administrator",
                "email": "admin@employeehub.local",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        admin.first_name = "System"
        admin.last_name = "Administrator"
        admin.email = "admin@employeehub.local"
        admin.is_staff = True
        admin.is_superuser = True
        admin.set_password("admin123")
        admin.save()

        department_data = {
            "Engineering": "Builds and maintains the organization's products and technology.",
            "Human Resources": "Supports people, culture, hiring, and employee development.",
            "Finance": "Manages budgeting, accounting, payroll, and financial planning.",
            "Marketing": "Leads brand communication, campaigns, and market growth.",
            "Operations": "Coordinates the day-to-day processes that keep the organization running.",
        }
        departments = {}
        for name, description in department_data.items():
            departments[name], _ = Department.objects.get_or_create(name=name, defaults={"description": description})

        employees = [
            (
                "EMP001",
                "Aarav",
                "Sharma",
                "aarav.sharma@example.com",
                "9876543201",
                "Engineering",
                "Senior Python Developer",
                "Full-time",
                "Active",
                85000,
            ),
            (
                "EMP002",
                "Ananya",
                "Verma",
                "ananya.verma@example.com",
                "9876543202",
                "Human Resources",
                "HR Manager",
                "Full-time",
                "Active",
                72000,
            ),
            (
                "EMP003",
                "Rohan",
                "Patel",
                "rohan.patel@example.com",
                "9876543203",
                "Finance",
                "Financial Analyst",
                "Full-time",
                "Active",
                61000,
            ),
            (
                "EMP004",
                "Ishita",
                "Mehta",
                "ishita.mehta@example.com",
                "9876543204",
                "Marketing",
                "Marketing Executive",
                "Full-time",
                "Active",
                52000,
            ),
            (
                "EMP005",
                "Vivaan",
                "Joshi",
                "vivaan.joshi@example.com",
                "9876543205",
                "Engineering",
                "Frontend Developer",
                "Full-time",
                "Active",
                68000,
            ),
            (
                "EMP006",
                "Diya",
                "Nair",
                "diya.nair@example.com",
                "9876543206",
                "Operations",
                "Operations Coordinator",
                "Full-time",
                "On Leave",
                48000,
            ),
            (
                "EMP007",
                "Kabir",
                "Singh",
                "kabir.singh@example.com",
                "9876543207",
                "Engineering",
                "QA Engineer",
                "Full-time",
                "Active",
                57000,
            ),
            (
                "EMP008",
                "Meera",
                "Iyer",
                "meera.iyer@example.com",
                "9876543208",
                "Human Resources",
                "Recruitment Specialist",
                "Part-time",
                "Active",
                43000,
            ),
            (
                "EMP009",
                "Aditya",
                "Khan",
                "aditya.khan@example.com",
                "9876543209",
                "Finance",
                "Accountant",
                "Full-time",
                "Inactive",
                45000,
            ),
            (
                "EMP010",
                "Sara",
                "Thomas",
                "sara.thomas@example.com",
                "9876543210",
                "Marketing",
                "Content Strategist",
                "Contract",
                "Active",
                50000,
            ),
            (
                "EMP011",
                "Arjun",
                "Reddy",
                "arjun.reddy@example.com",
                "9876543211",
                "Engineering",
                "DevOps Engineer",
                "Full-time",
                "Active",
                78000,
            ),
            (
                "EMP012",
                "Nisha",
                "Gupta",
                "nisha.gupta@example.com",
                "9876543212",
                "Operations",
                "Office Administrator",
                "Full-time",
                "Active",
                41000,
            ),
        ]
        employee_objects = []
        for index, item in enumerate(employees):
            employee_id, first, last, email, phone, dept, designation, employment_type, status, salary = item
            employee, _ = Employee.objects.update_or_create(
                employee_id=employee_id,
                defaults={
                    "first_name": first,
                    "last_name": last,
                    "email": email,
                    "phone": phone,
                    "gender": "Male"
                    if first in {"Aarav", "Rohan", "Vivaan", "Kabir", "Aditya", "Arjun"}
                    else "Female",
                    "department": departments[dept],
                    "designation": designation,
                    "joining_date": timezone.localdate() - timedelta(days=220 + index * 95),
                    "employment_type": employment_type,
                    "salary": salary,
                    "manager": "System Administrator",
                    "status": status,
                    "address": "Bhopal, Madhya Pradesh, India",
                    "emergency_name": "Family Contact",
                    "emergency_phone": f"9899{index:06d}",
                },
            )
            employee_objects.append(employee)

        today = timezone.localdate()
        for employee in employee_objects:
            Attendance.objects.get_or_create(
                employee=employee,
                date=today,
                defaults={
                    "status": "Present" if employee.status == "Active" else "Absent",
                    "check_in": "09:00" if employee.status == "Active" else None,
                    "check_out": "17:30" if employee.status == "Active" else None,
                    "remarks": "Demo attendance record",
                },
            )

        if employee_objects:
            LeaveRequest.objects.get_or_create(
                employee=employee_objects[5],
                leave_type="Casual Leave",
                start_date=today,
                end_date=today + timedelta(days=2),
                defaults={"reason": "Personal work", "status": "Pending"},
            )
            LeaveRequest.objects.get_or_create(
                employee=employee_objects[1],
                leave_type="Sick Leave",
                start_date=today - timedelta(days=10),
                end_date=today - timedelta(days=8),
                defaults={"reason": "Medical appointment", "status": "Approved", "approved_by": admin},
            )
            LeaveRequest.objects.get_or_create(
                employee=employee_objects[3],
                leave_type="Earned Leave",
                start_date=today + timedelta(days=12),
                end_date=today + timedelta(days=15),
                defaults={"reason": "Planned family trip", "status": "Pending"},
            )

        self.stdout.write(self.style.SUCCESS("Demo data is ready."))
        self.stdout.write("Login username: admin")
        self.stdout.write("Login password: admin123")
