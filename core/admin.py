from django.contrib import admin

from .models import Attendance, Department, Employee, LeaveRequest


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "employee_count", "created_at")
    search_fields = ("name",)

    @admin.display(description="Employees")
    def employee_count(self, obj):
        return obj.employees.count()


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("employee_id", "full_name", "department", "designation", "joining_date", "status")
    list_filter = ("status", "department", "employment_type", "gender")
    search_fields = ("employee_id", "first_name", "last_name", "email", "phone")
    list_select_related = ("department",)
    readonly_fields = ("created_at", "updated_at")


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("employee", "date", "status", "check_in", "check_out")
    list_filter = ("status", "date")
    search_fields = ("employee__first_name", "employee__last_name", "employee__employee_id")


@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ("employee", "leave_type", "start_date", "end_date", "days_display", "status", "applied_on")
    list_filter = ("status", "leave_type")
    search_fields = ("employee__first_name", "employee__last_name", "employee__employee_id")
    readonly_fields = ("applied_on",)

    @admin.display(description="Days")
    def days_display(self, obj):
        return obj.days
