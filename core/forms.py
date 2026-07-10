from django import forms
from django.contrib.auth import get_user_model

from .models import Attendance, Department, Employee, LeaveRequest


class StyledModelForm(forms.ModelForm):
    """Applies a consistent CSS class to every generated form control."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = f"{existing} form-control".strip()
            if field.required:
                field.widget.attrs["required"] = "required"


class EmployeeForm(StyledModelForm):
    class Meta:
        model = Employee
        fields = [
            "employee_id",
            "first_name",
            "last_name",
            "email",
            "phone",
            "gender",
            "date_of_birth",
            "address",
            "department",
            "designation",
            "joining_date",
            "employment_type",
            "salary",
            "manager",
            "status",
            "emergency_name",
            "emergency_phone",
            "notes",
        ]
        widgets = {
            "employee_id": forms.TextInput(attrs={"placeholder": "Leave blank to auto-generate"}),
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
            "joining_date": forms.DateInput(attrs={"type": "date"}),
            "address": forms.Textarea(attrs={"rows": 3}),
            "notes": forms.Textarea(attrs={"rows": 3}),
            "salary": forms.NumberInput(attrs={"min": "0", "step": "0.01"}),
        }

    def clean_employee_id(self):
        value = self.cleaned_data.get("employee_id", "").strip().upper()
        if value and not value.startswith("EMP"):
            raise forms.ValidationError("Employee ID should start with EMP, for example EMP001.")
        return value


class DepartmentForm(StyledModelForm):
    class Meta:
        model = Department
        fields = ["name", "description"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}


class AttendanceForm(StyledModelForm):
    class Meta:
        model = Attendance
        fields = ["employee", "date", "status", "check_in", "check_out", "remarks"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "check_in": forms.TimeInput(attrs={"type": "time"}),
            "check_out": forms.TimeInput(attrs={"type": "time"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["employee"].queryset = Employee.objects.filter(status="Active").order_by("first_name", "last_name")


class LeaveRequestForm(StyledModelForm):
    class Meta:
        model = LeaveRequest
        fields = ["employee", "leave_type", "start_date", "end_date", "reason"]
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "end_date": forms.DateInput(attrs={"type": "date"}),
            "reason": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["employee"].queryset = Employee.objects.filter(status="Active").order_by("first_name", "last_name")

    def clean(self):
        cleaned = super().clean()
        start = cleaned.get("start_date")
        end = cleaned.get("end_date")
        if start and end and end < start:
            raise forms.ValidationError("End date cannot be earlier than start date.")
        return cleaned


class LeaveStatusForm(StyledModelForm):
    class Meta:
        model = LeaveRequest
        fields = ["status", "decision_note"]


User = get_user_model()


class ProfileForm(StyledModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]
        widgets = {"email": forms.EmailInput()}
