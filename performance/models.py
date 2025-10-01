from django.db import models

class Performance(models.Model):
    employee = models.ForeignKey('employees.Employee', on_delete=models.CASCADE, related_name='performances')
    review_date = models.DateField()
    rating = models.PositiveSmallIntegerField()
    comments = models.TextField(blank=True)
    def __str__(self):
        return f"{self.employee} - {self.review_date} - {self.rating}"
