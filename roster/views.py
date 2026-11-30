from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render

from .models import Employee, Holiday, ShiftType, Skill, Team


@staff_member_required  # employee data includes night-work restrictions
def home(request):
    """Read-only overview of the roster data."""
    shift_types = list(
        ShiftType.objects.select_related("team").order_by("team__name", "order", "start_time")
    )
    for shift in shift_types:
        hours, minutes = divmod(shift.duration_minutes, 60)
        shift.duration_label = f"{hours}h {minutes:02d}m"
        shift.ends_next_day = shift.end_time <= shift.start_time

    context = {
        "employees": Employee.objects.select_related("team").prefetch_related("skills"),
        "shift_types": shift_types,
        "teams": Team.objects.order_by("name"),
        "skills": Skill.objects.order_by("code"),
        "holidays": Holiday.objects.all(),
    }
    return render(request, "roster/home.html", context)
