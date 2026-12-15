from django.db import models

# Create your models here.

class Employee(models.Model):

    name = models.CharField(max_length=30)

    Employee_id = models.PositiveIntegerField

    department = models.CharField(max_length=20)

    designation = models.CharField(max_length=20)

    salary = models.DecimalField()

    def __str__(self):
        
        return self.name