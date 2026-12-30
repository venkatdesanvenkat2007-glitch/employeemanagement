EMPLOYEE MANAGEMENT SYSTEM - DJANGO + SQLITE3
================================================

FEATURES
--------
1. Admin can add, view, edit and delete employee records.
2. Employee users can log in and view employee records only.
3. SQLite database is used. Django creates db.sqlite3 after migration.
4. Django authentication and CSRF protection are enabled.

REQUIREMENTS
------------
- Python 3.10 or later
- Internet connection for the first Django installation

INSTALLATION (Windows CMD / PowerShell)
---------------------------------------
1. Extract the ZIP file.
2. Open the extracted employee_management_django folder.
3. Open CMD or terminal in this folder (the folder containing manage.py).

4. Create virtual environment:
   py -m venv venv

5. Activate it:
   venv\Scripts\activate

6. Install Django:
   pip install -r requirements.txt

7. Create migration file for Employee model:
   python manage.py makemigrations employees

8. Apply migrations and create SQLite tables:
   python manage.py migrate

9. Create admin login:
   python manage.py createsuperuser
   Enter username, email and password when prompted.

10. Start server:
    python manage.py runserver

11. Open browser:
    http://127.0.0.1:8000/

LOGIN / USER SETUP
------------------
ADMIN:
- Log in using the superuser username and password.
- Admin can Add, View, Edit and Delete employees.

EMPLOYEE:
- To create a view-only employee login, keep the server running and open
  another terminal in the project folder.
- Activate the same virtual environment:
  venv\Scripts\activate
- Run:
  python manage.py createsuperuser
  DO NOT use this for an employee because superuser gets admin access.

  Instead create a normal user through Django shell:
  python manage.py shell

  Then enter:
  from django.contrib.auth.models import User
  User.objects.create_user(username="employee1", password="Employee@123")

  Exit shell:
  exit()

- Employee logs in at http://127.0.0.1:8000/ using:
  Username: employee1
  Password: Employee@123

IMPORTANT:
- A normal user created with create_user has is_staff=False and gets view-only access.
- Never set is_staff=True for an employee.
- Admin CRUD pages are protected on the server side, not just hidden in HTML.

USEFUL COMMANDS
---------------
Run server:
  python manage.py runserver

Create migrations after changing models.py:
  python manage.py makemigrations

Apply migrations:
  python manage.py migrate

Check project configuration:
  python manage.py check

Stop server:
  Ctrl + C

DATABASE
--------
Database file: db.sqlite3
It is created automatically after running "python manage.py migrate".
Do not expect db.sqlite3 to exist in the ZIP before the first migration.
