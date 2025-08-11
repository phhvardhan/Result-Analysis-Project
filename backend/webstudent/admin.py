from django.contrib import admin
from .models import Semester

@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ("student_id", "student_name", "subject", "score", "max_score", "exam_date")
    list_filter = ("subject", "exam_date")
    search_fields = ("student_id", "student_name", "subject")
