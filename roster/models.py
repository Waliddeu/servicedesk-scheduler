from django.db import models
from datetime import date, datetime, timedelta

class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Skill(models.Model):
    code = models.CharField(max_length=20, unique=True)   # "L2", "DE", "LEAD"
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class ShiftType(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="shift_types")
    code = models.CharField(max_length=4)                  # "M", "A", "N"
    name = models.CharField(max_length=50)                 # "Morning"
    start_time = models.TimeField()
    end_time = models.TimeField(help_text="Earlier than start = ends the next day")
    is_night = models.BooleanField(default=False)
    color = models.CharField(max_length=7, default="#dbeafe")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        unique_together = [("team", "code")]
        ordering = ["order", "start_time"]

    def __str__(self):
        return f"{self.code} {self.start_time:%H:%M}–{self.end_time:%H:%M}"

    @property
    def start_minutes(self) -> int:
        return self.start_time.hour * 60 + self.start_time.minute

    @property
    def duration_minutes(self) -> int:
        start = datetime.combine(date.min, self.start_time)
        end = datetime.combine(date.min, self.end_time)
        if end <= start:              # e.g. 22:00 -> 06:00 crosses midnight
            end += timedelta(days=1)
        return int((end - start).total_seconds() // 60)


class Holiday(models.Model):
    date = models.DateField(unique=True)
    name = models.CharField(max_length=100)

    class Meta:
        ordering = ["date"]

    def __str__(self):
        return f"{self.date} {self.name}"