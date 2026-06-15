# Setup Guide for Todo App

This guide provides step-by-step instructions for setting up the Todo App on different operating systems.

## Quick Start

### Option 1: Automated Setup (Recommended)

#### Windows:
```powershell
cd backend
.\setup_windows.bat
python run.py
```

#### macOS/Linux:
```bash
cd backend
chmod +x setup_mac_linux.sh
./setup_mac_linux.sh
source venv/bin/activate
python run.py
```

### Option 2: Manual Setup

See the [README.md](README.md#getting-started) for detailed manual setup instructions.

---

## Detailed Manual Setup

### Windows (PowerShell)

```powershell
# 1. Navigate to backend directory
cd todo-app\backend

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt

# 5. Copy environment config (optional)
copy .env.example .env

# 6. Run the server
python run.py

# 7. Open browser
# http://localhost:8000
```

If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### Windows (Command Prompt)

```cmd
REM 1. Navigate to backend directory
cd todo-app\backend

REM 2. Create virtual environment
python -m venv venv

REM 3. Activate virtual environment
venv\Scripts\activate

REM 4. Install dependencies
pip install -r requirements.txt

REM 5. Copy environment config (optional)
copy .env.example .env

REM 6. Run the server
python run.py

REM 7. Open browser: http://localhost:8000
```

---

### macOS

```bash
# 1. Install Homebrew (if not already installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 2. Install Python (if not already installed)
brew install python3

# 3. Navigate to backend directory
cd todo-app/backend

# 4. Create virtual environment
python3 -m venv venv

# 5. Activate virtual environment
source venv/bin/activate

# 6. Install dependencies
pip install -r requirements.txt

# 7. Copy environment config (optional)
cp .env.example .env

# 8. Run the server
python run.py

# 9. Open browser: http://localhost:8000
```

---

### Linux (Ubuntu/Debian)

```bash
# 1. Update package manager
sudo apt-get update

# 2. Install Python and pip (if not already installed)
sudo apt-get install python3 python3-pip python3-venv

# 3. Navigate to backend directory
cd todo-app/backend

# 4. Create virtual environment
python3 -m venv venv

# 5. Activate virtual environment
source venv/bin/activate

# 6. Install dependencies
pip install -r requirements.txt

# 7. Copy environment config (optional)
cp .env.example .env

# 8. Run the server
python run.py

# 9. Open browser: http://localhost:8000
```

---

## Verify Installation

After completing setup, verify everything is working:

```bash
# Should show Python version
python --version

# Should show installed packages
pip list | grep -E "fastapi|sqlalchemy|pydantic"

# Should start the server without errors
python run.py
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

---

## Running Tests

```bash
# Make sure virtual environment is activated
source venv/bin/activate  # or .\venv\Scripts\activate on Windows

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_todo_service.py -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

---

## Environment Variables

The app uses environment variables from `.env` file. Copy from `.env.example`:

```bash
cp .env.example .env  # macOS/Linux
copy .env.example .env  # Windows
```

Available variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `APP_NAME` | Todo App | Application name |
| `DEBUG` | false | Enable debug logging |
| `DATABASE_URL` | sqlite:///./todo.db | Database connection string |

### Custom Database Location

To use a different database location, set `DATABASE_URL` in `.env`:

**Relative path (from backend directory):**
```
DATABASE_URL=sqlite:///./data/app.db
```

**Absolute path:**
```
DATABASE_URL=sqlite:////var/lib/todo-app/todo.db
```

---

## Troubleshooting

### "python: command not found"
Python is not installed or not in PATH. Install Python:
- **Windows**: https://www.python.org/downloads/
- **macOS**: `brew install python3`
- **Linux**: `sudo apt-get install python3`

### "pip: command not found"
Python is installed but pip isn't. Try:
```bash
python -m pip install --upgrade pip
```

### "No module named 'app'"
You're not in the backend directory. Make sure to run from:
```bash
cd todo-app/backend
```

### "Port 8000 already in use"
Another process is using port 8000. Kill it or change the port:

**Find and kill process:**
- macOS/Linux: `lsof -ti:8000 | xargs kill -9`
- Windows: `netstat -ano | findstr :8000` then `taskkill /PID <PID> /F`

**Change port** in `backend/run.py`:
```python
uvicorn.run("app.main:app", host="0.0.0.0", port=8001, reload=True)
```

### Virtual environment not activating
- **Windows PowerShell**: Check execution policy (see Windows section above)
- **macOS/Linux**: Ensure script has execute permission: `chmod +x venv/bin/activate`

### Database file not created
- Ensure the `backend/` directory is writable
- Check for permission errors in the console
- Try deleting `.env` and letting the app use defaults

---

## Need Help?

1. Check the [README.md](README.md#troubleshooting) Troubleshooting section
2. Read the error message in the terminal carefully
3. Verify Python is installed: `python --version`
4. Verify dependencies are installed: `pip list`
5. Check that port 8000 is available

---

## Next Steps

After setup, you can:

- View the API documentation at **http://localhost:8000/docs**
- Edit and create todos through the web interface
- Run tests with `pytest tests/ -v`
- Read [README.md](README.md) for more information
