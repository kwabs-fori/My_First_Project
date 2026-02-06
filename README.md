# School Management System (Django)

A Django + SQLite School Management System with an admin-only login and a Bootstrap dashboard.

## Features
- Admin login (staff-only access)
- Student management (add, edit, delete, view)
- Teacher management (add, edit, delete, view)
- Class and subject assignment
- Attendance tracking
- Results entry and report card generation
- SQLite database backend

## Project Structure
```text
My_First_Project/
├── manage.py
├── requirements.txt
├── README.md
├── school_management_system/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── school/
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── static/css/style.css
    └── templates/
        ├── base.html
        ├── dashboard.html
        ├── auth/login.html
        ├── results/report_card.html
        └── school/
            ├── student_list.html / student_form.html / student_confirm_delete.html
            ├── teacher_list.html / teacher_form.html / teacher_confirm_delete.html
            ├── schoolclass_list.html / schoolclass_form.html / schoolclass_confirm_delete.html
            ├── subject_list.html / subject_form.html / subject_confirm_delete.html
            ├── attendance_list.html / attendance_form.html / attendance_confirm_delete.html
            └── result_list.html / result_form.html / result_confirm_delete.html
```

## Setup Instructions
1. **Create a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

4. **Create admin user**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run development server**
   ```bash
   python manage.py runserver
   ```

6. **Access application**
   - App dashboard: `http://127.0.0.1:8000/`
   - Django admin: `http://127.0.0.1:8000/admin/`

## Usage Flow
- Login using a staff/superuser account.
- Add teachers and classes.
- Assign subjects to classes and teachers.
- Add students.
- Record attendance per student/date.
- Enter exam results and open report cards from the Students page.
