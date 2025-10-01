from django.db import models

class Employee(models.Model):
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120, blank=True)
    email = models.EmailField(unique=True)
    department = models.ForeignKey('departments.Department', on_delete=models.SET_NULL, null=True, related_name='employees')
    role = models.CharField(max_length=100, blank=True)
    date_joined = models.DateField(null=True, blank=True)
    def __str__(self):
        return f"{self.first_name} {self.last_name}".strip()
