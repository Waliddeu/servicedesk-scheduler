from django.contrib import admin
from .models import Employee, Holiday, ShiftType, Skill, Team

admin.site.register([Team, Skill, ShiftType, Holiday])


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ["full_name", "team", "contract_type", "fte", "night_work_allowed", "is_active"]
    list_filter = ["team", "contract_type", "skills", "night_work_allowed"]
    search_fields = ["full_name"]
    filter_horizontal = ["skills"]