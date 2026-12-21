from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'student_name',
        'email',
        'phone',
        'course',
        'age',
        'joined_date'
    )

admin.site.register(Student, StudentAdmin)