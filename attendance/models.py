from django.db import models

class Attendance(models.Model):
    STATUS_CHOICES = [('P','Present'),('A','Absent'),('L','Leave')]
    employee = models.ForeignKey('employees.Employee', on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='P')
    check_in = models.TimeField(null=True, blank=True)
    check_out = models.TimeField(null=True, blank=True)
    def __str__(self):
        return f"{self.employee} - {self.date} - {self.status}"
