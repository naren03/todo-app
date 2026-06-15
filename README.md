# TodoApp

A single-user todo list web application built with **FastAPI**, **SQLAlchemy**, **SQLite**, and **Vanilla JS**.

---

## Tech Stack

| Layer       | Technology                       |
| ----------- | -------------------------------- |
| Backend API | FastAPI + Uvicorn                |
| ORM         | SQLAlchemy 2.0 (sync)            |
| Database    | SQLite (file-based, zero config) |
| Frontend    | Vanilla JS + HTML5 + CSS3        |
| Validation  | Pydantic v2                      |
| Testing     | Pytest                           |

---

## Project Structure

```
todo-app/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py                # App settings via pydantic-settings
│   │   ├── database.py              # SQLAlchemy engine, session, Base
│   │   ├── main.py                  # FastAPI app, CORS, router, startup
│   │   ├── models/
│   │   │   └── todo.py              # SQLAlchemy Todo model (enums: Priority, Status)
│   │   ├── schemas/
│   │   │   └── todo.py              # Pydantic DTOs: Create, Update, Response, Stats
│   │   ├── repositories/
│   │   │   ├── base.py              # Abstract generic BaseRepository (OOP)
│   │   │   └── todo_repository.py   # TodoRepository — CRUD + stats queries
│   │   ├── services/
│   │   │   └── todo_service.py      # TodoService — business logic, HTTP error handling
│   │   └── api/routes/
│   │       └── todos.py             # FastAPI router — 7 REST endpoints
│   ├── tests/
│   │   ├── conftest.py              # In-memory SQLite fixtures
│   │   └── test_todo_service.py     # 17 unit tests covering all operations
│   ├── requirements.txt
│   ├── .env.example
│   └── run.py                       # Entry point (uvicorn)
│
└── frontend/
    ├── index.html                   # Single-page app shell
    ├── css/style.css                # Responsive, modern styles
    └── js/
        ├── api.js                   # ApiClient class (fetch wrappers)
        └── app.js                   # UI logic, event handling, DOM rendering
```

---

## Features

- **Create** todos with title, description, priority, status, and optional due date
- **List** all todos with filter by status and/or priority
- **Edit** any todo via a modal form
- **Toggle** complete / pending with a single click
- **Delete** todos with confirmation
- **Stats bar** — live counts of total, pending, in progress, completed, high priority, overdue
- **Overdue detection** — highlights past-due incomplete todos

### Todo Fields

| Field         | Type              | Values                                  |
| ------------- | ----------------- | --------------------------------------- |
| `title`       | string (required) | 1–255 characters                        |
| `description` | string (optional) | Free text                               |
| `priority`    | enum              | `low` / `medium` / `high`               |
| `status`      | enum              | `pending` / `in_progress` / `completed` |
| `due_date`    | date (optional)   | ISO 8601 (`YYYY-MM-DD`)                 |

---

## Getting Started

### Prerequisites

- **Python 3.8+** ([download](https://www.python.org/downloads/))
- **pip** (usually bundled with Python)

### Installation

#### Step 1: Navigate to the backend directory

```bash
cd todo-app/backend
```

#### Step 2: Create a virtual environment

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate
```

#### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

#### Step 4: Set up environment variables (optional)

```bash
# Copy the example env file
cp .env.example .env    # macOS/Linux
copy .env.example .env  # Windows
```

Edit `.env` if you want to customize:
- `DEBUG=true/false` — Enable verbose logging
- `DATABASE_URL` — SQLite path (defaults to `./todo.db` in the backend directory)
- `APP_NAME` — Application name

#### Step 5: Run the server

```bash
python run.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

#### Step 6: Access the application

Open your browser and navigate to:
- **http://localhost:8000** — Full app (frontend + API)
- **http://localhost:8000/docs** — Interactive API documentation (Swagger UI)
- **http://localhost:8000/openapi.json** — OpenAPI schema

Alternatively, open `frontend/index.html` directly in your browser (the app is fully functional standalone).

---

## API Endpoints

| Method   | Path                     | Description                                             |
| -------- | ------------------------ | ------------------------------------------------------- |
| `GET`    | `/api/todos`             | List all todos (`?filter_status=`, `?filter_priority=`) |
| `POST`   | `/api/todos`             | Create a new todo                                       |
| `GET`    | `/api/todos/{id}`        | Get a single todo                                       |
| `PUT`    | `/api/todos/{id}`        | Update a todo (partial or full)                         |
| `DELETE` | `/api/todos/{id}`        | Delete a todo                                           |
| `PATCH`  | `/api/todos/{id}/status` | Update only the status                                  |
| `GET`    | `/api/todos/stats`       | Aggregate stats                                         |

Interactive docs available at **http://localhost:8000/docs** (Swagger UI).

---

## Running Tests

```bash
cd backend

# Activate virtual environment (if not already activated)
source venv/bin/activate          # macOS/Linux
# or
.\venv\Scripts\activate           # Windows

# Run tests
pytest tests/ -v
```

All tests use an in-memory SQLite database — no setup required.

---

## Troubleshooting

### "No module named 'app'" or "ModuleNotFoundError"
- Ensure you're in the `backend/` directory when running `python run.py`
- Verify virtual environment is activated (should see `(venv)` in your terminal prompt)

### "Port 8000 already in use"
- Change the port in `backend/run.py` (modify the `port=8000` parameter)
- Or kill the existing process using port 8000:
  - **macOS/Linux:** `lsof -ti:8000 | xargs kill -9`
  - **Windows:** `netstat -ano | findstr :8000` then `taskkill /PID <PID> /F`

### Static files (CSS/JS) not loading
- Ensure you're accessing the app via `http://localhost:8000` (not via `file://`)
- Clear browser cache and reload (Ctrl+Shift+R or Cmd+Shift+R)
- Check browser console for 404 errors

### Database file not found after restart
- The database is created automatically in `backend/todo.db`
- Ensure the backend process had permission to write to the `backend/` directory
- On Linux/macOS, check file permissions: `ls -la backend/todo.db`

### Virtual environment not activating (Windows PowerShell)
If you see an execution policy error:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### "pip: command not found"
Ensure Python is installed and in your PATH:
```bash
python --version
python -m pip --version
```

---

## Development Tips

### Hot Reload
The server automatically reloads when you modify Python files. The frontend doesn't require a build process — just edit the files and refresh the browser.

### Debug Mode
Enable debug logging in `.env`:
```
DEBUG=true
```
This will:
- Print SQL queries to console
- Enable verbose logging
- Reload faster on file changes

### Database Reset
To reset the database and start fresh:
1. Stop the server (Ctrl+C)
2. Delete `backend/todo.db`
3. Restart the server

### Database Inspection
To inspect or query the database directly:
```bash
# macOS/Linux
sqlite3 backend/todo.db

# Windows - install SQLite or use any SQL viewer
```

Inside SQLite:
```sql
.tables                          -- List all tables
SELECT * FROM todos;             -- View all todos
SELECT COUNT(*) FROM todos;      -- Count todos
.quit                            -- Exit
```

---

## Architecture

The backend follows a layered OOP architecture:

```
HTTP Request
    │
    ▼
FastAPI Router (api/routes/todos.py)
    │  — request validation via Pydantic schemas
    ▼
TodoService (services/todo_service.py)
    │  — business logic, raises HTTP exceptions
    ▼
TodoRepository (repositories/todo_repository.py)
    │  — extends abstract BaseRepository
    ▼
SQLAlchemy Session → SQLite Database
```

---

## Deployment

### Production Checklist

Before deploying to production:

1. **Environment Variables** — Set in your hosting platform:
   ```
   DEBUG=false
   APP_NAME=Todo App
   DATABASE_URL=sqlite:////var/lib/todo-app/todo.db  # Use absolute path on server
   ```

2. **CORS Settings** — In `backend/app/main.py`, restrict `allow_origins` to your frontend domain:
   ```python
   allow_origins=["https://yourdomain.com", "https://www.yourdomain.com"]
   ```

3. **Database** — For production, consider migrating from SQLite to PostgreSQL:
   ```
   DATABASE_URL=postgresql://user:password@localhost:5432/tododb
   ```
   (Requires `pip install psycopg2-binary`)

4. **ASGI Server** — Use a production server instead of uvicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app
   ```

5. **SSL/HTTPS** — Use a reverse proxy (nginx, Apache) or platform like Heroku/Railway

### Deployment Platforms

- **Heroku**: Create a `Procfile` with `web: gunicorn app.main:app`
- **Railway.app**: Push to GitHub, connect repo
- **PythonAnywhere**: Upload files, configure WSGI
- **AWS EC2**: Install Python, dependencies, use systemd for auto-start

---

## License

This project is open source and available under the MIT License.

---

## Questions?

For issues or questions:
1. Check the **Troubleshooting** section above
2. Review the **API Endpoints** documentation at `/docs`
3. Inspect the backend logs for error messages
4. Check that all Python dependencies are installed: `pip list`
