from django.test import TestCase
from .models import Employee
class SimpleTest(TestCase):
    def test_create_employee(self):
        e = Employee.objects.create(first_name='T', email='t@example.com')
        self.assertEqual(e.first_name, 'T')
