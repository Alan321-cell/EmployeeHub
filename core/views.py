import csv
from datetime import date as date_class

from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.core.paginator import Paginator
from django.db import IntegrityError
from django.db.models import Count, Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import (
    AttendanceForm,
    DepartmentForm,
    EmployeeForm,
    LeaveRequestForm,
    LeaveStatusForm,
    ProfileForm,
)
from .models import Attendance, Department, Employee, LeaveRequest


def _paginate(request, queryset, per_page=10):
    paginator = Paginator(queryset, per_page)
    return paginator.get_page(request.GET.get("page"))


@login_required
def dashboard(request):
    today = timezone.localdate()
    employees = Employee.objects.all()
    context = {
        "total_employees": employees.count(),
        "active_employees": employees.filter(status="Active").count(),
        "on_leave_employees": employees.filter(status="On Leave").count(),
        "department_count": Department.objects.count(),
        "pending_leaves": LeaveRequest.objects.filter(status="Pending").count(),
        "attendance_today": Attendance.objects.filter(date=today).count(),
        "recent_employees": Employee.objects.select_related("department").order_by("-created_at")[:5],
        "department_stats": Department.objects.annotate(total=Count("employees")).order_by("-total", "name")[:6],
        "today": today,
    }
    return render(request, "core/dashboard.html", context)


@login_required
def employee_list(request):
    query = request.GET.get("q", "").strip()
    department_id = request.GET.get("department", "").strip()
    status = request.GET.get("status", "").strip()

    employees = Employee.objects.select_related("department").all()
    if query:
        employees = employees.filter(
            Q(employee_id__icontains=query)
            | Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(email__icontains=query)
            | Q(designation__icontains=query)
        )
    if department_id:
        employees = employees.filter(department_id=department_id)
    if status:
        employees = employees.filter(status=status)

    context = {
        "employees": _paginate(request, employees, 10),
        "departments": Department.objects.all(),
        "query": query,
        "selected_department": department_id,
        "selected_status": status,
        "status_choices": Employee.STATUS_CHOICES,
    }
    return render(request, "core/employee_list.html", context)


@login_required
def employee_detail(request, pk):
    employee = get_object_or_404(Employee.objects.select_related("department"), pk=pk)
    recent_attendance = employee.attendance_records.order_by("-date")[:5]
    recent_leaves = employee.leave_requests.order_by("-applied_on")[:5]
    return render(
        request,
        "core/employee_detail.html",
        {"employee": employee, "recent_attendance": recent_attendance, "recent_leaves": recent_leaves},
    )


@login_required
def employee_create(request):
    form = EmployeeForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        employee = form.save()
        messages.success(request, f"{employee.full_name} was added successfully.")
        return redirect("employee_detail", pk=employee.pk)
    return render(
        request,
        "core/employee_form.html",
        {"form": form, "page_title": "Add Employee", "button_text": "Save Employee"},
    )


@login_required
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    form = EmployeeForm(request.POST or None, instance=employee)
    if request.method == "POST" and form.is_valid():
        employee = form.save()
        messages.success(request, f"{employee.full_name} was updated successfully.")
        return redirect("employee_detail", pk=employee.pk)
    return render(
        request,
        "core/employee_form.html",
        {"form": form, "page_title": "Edit Employee", "button_text": "Update Employee", "employee": employee},
    )


@login_required
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == "POST":
        name = employee.full_name
        employee.delete()
        messages.success(request, f"{name} was deleted.")
        return redirect("employee_list")
    return render(request, "core/confirm_delete.html", {"object": employee, "object_type": "employee"})


@login_required
def department_list(request):
    query = request.GET.get("q", "").strip()
    departments = Department.objects.annotate(total_employees=Count("employees")).order_by("name")
    if query:
        departments = departments.filter(Q(name__icontains=query) | Q(description__icontains=query))
    return render(
        request, "core/department_list.html", {"departments": _paginate(request, departments, 10), "query": query}
    )


@login_required
def department_create(request):
    form = DepartmentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        department = form.save()
        messages.success(request, f"{department.name} department was created.")
        return redirect("department_list")
    return render(
        request,
        "core/department_form.html",
        {"form": form, "page_title": "Add Department", "button_text": "Save Department"},
    )


@login_required
def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)
    form = DepartmentForm(request.POST or None, instance=department)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Department was updated successfully.")
        return redirect("department_list")
    return render(
        request,
        "core/department_form.html",
        {"form": form, "page_title": "Edit Department", "button_text": "Update Department"},
    )


@login_required
def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)
    if request.method == "POST":
        if department.employees.exists():
            messages.error(request, "This department cannot be deleted while it has employees assigned to it.")
        else:
            department.delete()
            messages.success(request, "Department was deleted.")
        return redirect("department_list")
    return render(request, "core/confirm_delete.html", {"object": department, "object_type": "department"})


@login_required
def attendance_list(request):
    selected_date = request.GET.get("date", "").strip()
    status = request.GET.get("status", "").strip()
    attendance = Attendance.objects.select_related("employee", "employee__department").all()
    if selected_date:
        try:
            attendance = attendance.filter(date=date_class.fromisoformat(selected_date))
        except ValueError:
            selected_date = ""
    if status:
        attendance = attendance.filter(status=status)
    context = {
        "attendance_records": _paginate(request, attendance, 12),
        "selected_date": selected_date,
        "selected_status": status,
        "status_choices": Attendance.STATUS_CHOICES,
    }
    return render(request, "core/attendance_list.html", context)


@login_required
def attendance_create(request):
    form = AttendanceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            record = form.save()
        except IntegrityError:
            form.add_error(None, "Attendance for this employee and date already exists.")
        else:
            messages.success(request, f"Attendance for {record.employee.full_name} was recorded.")
            return redirect("attendance_list")
    return render(request, "core/attendance_form.html", {"form": form})


@login_required
def leave_list(request):
    query = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()
    leaves = LeaveRequest.objects.select_related("employee", "employee__department", "approved_by").all()
    if query:
        leaves = leaves.filter(
            Q(employee__employee_id__icontains=query)
            | Q(employee__first_name__icontains=query)
            | Q(employee__last_name__icontains=query)
        )
    if status:
        leaves = leaves.filter(status=status)
    return render(
        request,
        "core/leave_list.html",
        {
            "leave_requests": _paginate(request, leaves, 10),
            "query": query,
            "selected_status": status,
            "status_choices": LeaveRequest.STATUS_CHOICES,
        },
    )


@login_required
def leave_create(request):
    form = LeaveRequestForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        leave = form.save()
        messages.success(request, f"Leave request for {leave.employee.full_name} was submitted.")
        return redirect("leave_list")
    return render(request, "core/leave_form.html", {"form": form})


@login_required
def leave_update_status(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    if request.method == "POST":
        form = LeaveStatusForm(request.POST, instance=leave)
        if form.is_valid():
            leave = form.save(commit=False)
            leave.approved_by = request.user if leave.status != "Pending" else None
            leave.save()
            messages.success(request, "Leave request status was updated.")
    return redirect("leave_list")


@login_required
def reports(request):
    employees = Employee.objects.select_related("department").all()
    if request.GET.get("format") == "csv":
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = 'attachment; filename="employee_report.csv"'
        writer = csv.writer(response)
        writer.writerow(
            [
                "Employee ID",
                "Name",
                "Email",
                "Phone",
                "Department",
                "Designation",
                "Joining Date",
                "Employment Type",
                "Salary",
                "Status",
            ]
        )
        for employee in employees:
            writer.writerow(
                [
                    employee.employee_id,
                    employee.full_name,
                    employee.email,
                    employee.phone,
                    employee.department.name if employee.department else "",
                    employee.designation,
                    employee.joining_date,
                    employee.employment_type,
                    employee.salary,
                    employee.status,
                ]
            )
        return response

    context = {
        "employees": employees,
        "total_salary": sum(employee.salary for employee in employees),
        "active_count": employees.filter(status="Active").count(),
        "inactive_count": employees.filter(status="Inactive").count(),
        "department_stats": Department.objects.annotate(total=Count("employees")).order_by("-total", "name"),
    }
    return render(request, "core/reports.html", context)


@login_required
def profile(request):
    form = ProfileForm(request.POST or None, instance=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your profile was updated.")
        return redirect("profile")
    return render(request, "core/profile.html", {"form": form})


@login_required
def change_password(request):
    form = PasswordChangeForm(request.user, request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, "Your password was changed successfully.")
        return redirect("profile")
    return render(request, "core/change_password.html", {"form": form})
