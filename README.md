# Diet and Nutrition Tracker

A Django + SQLite web application for recording meals and monitoring daily calories, protein, carbohydrates and fat.

## Features
- User registration, login and logout
- Admin and regular-user access (Django superuser is Admin)
- Food catalog: add, edit and delete personal food items
- Meal log: add, view, edit and delete meal entries
- Search meals and filter by date
- Daily nutrition totals and progress bars
- Responsive layout and interactive confirmation / live quantity preview

## Run on Windows (PowerShell)
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations tracker
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

Register a normal account from the website. Create a superuser with `createsuperuser` for the Admin role. Admin site: http://127.0.0.1:8000/admin/

## Notes
- The project intentionally does not include a virtual environment or an old database.
- Run migrations after extracting the ZIP.
- Nutrition values are estimates entered by the user; they are not medical advice.
