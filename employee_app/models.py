from django.db import models

# Create your models here.
from django.db import models

class Employee(models.Model):

    emp_id = models.IntegerField(unique=True)
    emp_name = models.CharField(max_length=100)
    emp_salary = models.FloatField()
    emp_email = models.EmailField()
    def __str__(self):
        return self.emp_name