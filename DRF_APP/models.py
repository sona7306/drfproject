from django.db import models


class student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    roll_no = models.IntegerField()
    department = models.CharField(max_length=100)