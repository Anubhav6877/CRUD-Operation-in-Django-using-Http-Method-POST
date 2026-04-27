

from django.db import models

class Student(models.Model):
    rollno=models.IntegerField()
    name=models.CharField(max_length=30)
    age=models.IntegerField()
    section=models.CharField(max_length=5)
    sem=models.IntegerField()
