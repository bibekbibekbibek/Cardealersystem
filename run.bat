@echo off
cd /d "%~dp0"
echo ========================================
echo  AutoDealer Pro - Starting...
echo ========================================

if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

echo Installing Django...
call venv\Scripts\pip install "Django>=4.2,<5.0"

echo Running migrations...
call venv\Scripts\python manage.py migrate

echo Loading sample data...
call venv\Scripts\python manage.py seed_data

echo.
echo ========================================
echo  Server starting at http://127.0.0.1:8000/
echo  Login: admin / admin123
echo  Press Ctrl+C to stop
echo ========================================
echo.

call venv\Scripts\python manage.py runserver
pause
