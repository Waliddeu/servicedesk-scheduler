from django.contrib import admin
from .models import Team, Skill, ShiftType, Holiday

admin.site.register([Team, Skill, ShiftType, Holiday])