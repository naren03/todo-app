@echo off
REM Setup script for Windows - Creates venv and installs dependencies

echo.
echo ========================================
echo   Todo App - Windows Setup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [1/4] Python found: 
python --version

REM Check if we're in the backend directory
if not exist "run.py" (
    echo ERROR: run.py not found. Please run this script from the backend/ directory
    pause
    exit /b 1
)

echo [2/4] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo [3/4] Activating virtual environment and installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo [4/4] Copying .env.example to .env (if not exists)...
if not exist ".env" (
    copy .env.example .env
    echo Created .env file from template
) else (
    echo .env already exists, skipping
)

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo To start the server, run:
echo   python run.py
echo.
echo The app will be available at:
echo   http://localhost:8000
echo.
echo To deactivate the virtual environment later, type:
echo   deactivate
echo.
pause
