# Employee Project - Starter

## Overview
Starter Django project with apps:
- employees
- departments
- attendance
- performance

Includes:
- Django REST Framework viewsets + routers
- JWT authentication (simplejwt)
- Swagger UI (drf-yasg)
- management command to seed data

## Quick start
1. Create virtualenv and activate
2. pip install -r requirements.txt
3. cp .env.example .env
4. python manage.py migrate
5. python manage.py createsuperuser
6. python manage.py seed_data
7. python manage.py runserver
8. Visit /swagger/ for API docs

## Notes
- Remove secrets from settings before publishing.
