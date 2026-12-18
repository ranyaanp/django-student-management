
from django.db import models

class Student(models.Model):
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=100)
    age = models.IntegerField()
    joined_date = models.DateField()

    def __str__(self):
        return self.student_name
