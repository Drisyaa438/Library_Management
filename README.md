# Django Library Management System

## Project Overview
A simple library management system built with Django and Django REST Framework (DRF) with JWT authentication.  
This project demonstrates:

- REST API for managing Books and Loans
- Signals to automatically adjust `available_copies`
- Celery task to send reminders for overdue loans
- Query optimizations using `select_related` and `prefetch_related`
- JWT authentication & permission control

## Features
1. Borrow and return books with automatic available copies update
2. View books as unauthenticated user (read-only)
3. Celery task prints overdue loan reminders
4. Admin interface for managing books and loans

## Technology Stack
- Django 5.2
- Django REST Framework
- Simple JWT
- Celery + Redis
- SQLite (can be replaced with PostgreSQL)
- Python 3.11

## API Endpoints
- `GET /api/books/` → List all books (public)
- `POST /api/loans/` → Borrow book (JWT required)
- `PATCH /api/loans/<id>/return_book/` → Return book (JWT required)
- JWT Token: `POST /api/token/` → Get access & refresh tokens

## How to Run Locally
1. Clone repo: `git clone <repo-link>`
2. Create virtualenv: `python -m venv env`
3. Activate env: `env\Scripts\activate`
4. Install requirements: `pip install -r requirements.txt`
5. Run migrations: `python manage.py migrate`
6. Create superuser: `python manage.py createsuperuser`
7. Start server: `python manage.py runserver`
8. Start Redis & Celery (if testing reminders)

## Notes
- `available_copies` updates automatically on loan create/return or book total copy change
- Celery prints reminders for overdue loans to console
