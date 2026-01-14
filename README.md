# Travel Site Django Project

A Django-based travel booking website with tour packages, booking management, and admin dashboard.

## Features

- Tour package browsing and booking
- User authentication and authorization
- Admin dashboard for managing tours and bookings
- Check-in functionality
- Responsive design

## Setup Instructions

1. Clone the repository
2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install django
   ```
4. Run migrations:
   ```bash
   python manage.py migrate
   ```
5. Create superuser for admin access:
   ```bash
   python manage.py createsuperuser
   ```
6. Run development server:
   ```bash
   python manage.py runserver
   ```

## Access

- Main site: http://127.0.0.1:8000/
- Admin dashboard: http://127.0.0.1:8000/admin/

## Project Structure

- `tours/` - Main application with models, views, and templates
- `travel_site/` - Django project settings
- `templates/` - HTML templates
- `static/` - CSS, JavaScript, and images
- `media/` - User uploaded files
