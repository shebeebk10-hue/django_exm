from django.db import models
from django.contrib.auth.models import User


class Department(models.Model):
    dept_no = models.CharField(max_length=20, unique=True)
    dept_name = models.CharField(max_length=100)

    def __str__(self):
        return self.dept_name


class Employee(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # ✅ changed

    emp_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    photo = models.ImageField(upload_to='employee_photos/', null=True, blank=True)  # ✅ added
    
    
    def __str__(self):
        return self.name
