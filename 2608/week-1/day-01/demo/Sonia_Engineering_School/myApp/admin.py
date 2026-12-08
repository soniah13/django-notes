from django.contrib import admin
from .models import *

# Register your models here.

# it takes your models and displays them in your admin dashboard
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    search_fields = ["student_name"]
    list_filter = ["enrolled",]
    list_display = ["student_name",'student_email', "enrolled", "is_enrolled"]