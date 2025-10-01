from django.core.management.base import BaseCommand
from employees.models import Employee
from departments.models import Department
from attendance.models import Attendance
from performance.models import Performance
from datetime import date, time

class Command(BaseCommand):
    help = 'Seed database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding data...')
        # create departments
        d1, _ = Department.objects.get_or_create(name='Engineering', defaults={'description':'Eng team'})
        d2, _ = Department.objects.get_or_create(name='HR', defaults={'description':'HR team'})
        # create employees
        e1, _ = Employee.objects.get_or_create(first_name='Garv', last_name='Agarwal', email='garv@example.com', department=d1, role='Engineer', date_joined=date(2023,1,1))
        e2, _ = Employee.objects.get_or_create(first_name='Ananya', last_name='Yadav', email='ananya@example.com', department=d2, role='HR', date_joined=date(2022,5,10))
        # attendances
        Attendance.objects.get_or_create(employee=e1, date=date.today(), status='P', check_in=time(9,0), check_out=time(17,0))
        # performance
        Performance.objects.get_or_create(employee=e1, review_date=date(2024,6,1), rating=4, comments='Good')
        self.stdout.write('Done.')
