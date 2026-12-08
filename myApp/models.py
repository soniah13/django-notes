from django.db import models

# Create your models here.

# This is where you define your models = table in database
# you define the data structure
class Student(models.Model):
    student_name = models.CharField(max_length=50)
    student_email = models.EmailField(unique=True)
    enrolled = models.DateTimeField(auto_now_add=True)
    is_enrolled = models.BooleanField(null=True)

    def __str__(self):
        return f"{self.student_email}"
