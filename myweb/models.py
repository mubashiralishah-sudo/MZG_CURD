from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    passing_year = models.IntegerField()

    def __str__(self):
        return self.name