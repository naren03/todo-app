# Todo App - Developer Quick Reference

## Project Overview

A full-stack single-user todo application:
- **Backend**: FastAPI + SQLAlchemy + SQLite
- **Frontend**: Vanilla JavaScript + HTML5 + CSS3
- **Database**: SQLite (auto-initialized)

## Directory Structure

```
todo-app/
├── .gitignore                  # Git ignore rules
├── README.md                   # Main documentation
├── SETUP.md                    # Setup instructions for different OS
│
├── backend/
│   ├── venv/                   # Virtual environment (created locally)
│   ├── .env                    # Environment config (local, git-ignored)
│   ├── .env.example            # Environment template
│   ├── requirements.txt        # Python dependencies
│   ├── run.py                  # Entry point
│   ├── setup_windows.bat       # Auto setup for Windows
│   ├── setup_mac_linux.sh      # Auto setup for macOS/Linux
│   ├── todo.db                 # SQLite database (auto-created, git-ignored)
│   │
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py             # FastAPI app configuration
│   │   ├── config.py           # Settings management
│   │   ├── database.py         # SQLAlchemy setup
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── todo.py         # Todo ORM model
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   └── todo.py         # Pydantic request/response DTOs
│   │   ├── repositories/
│   │   │   ├── __init__.py
│   │   │   ├── base.py         # Base repository class
│   │   │   └── todo_repository.py  # Todo data access
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── todo_service.py # Business logic
│   │   └── api/
│   │       ├── __init__.py
│   │       └── routes/
│   │           ├── __init__.py
│   │           └── todos.py    # API endpoints
│   │
│   └── tests/
│       ├── __init__.py
│       ├── conftest.py         # Test fixtures
│       └── test_todo_service.py # Unit tests
│
└── frontend/
    ├── index.html              # Single-page app shell
    ├── css/
    │   └── style.css           # Responsive styling
    └── js/
        ├── api.js              # HTTP API client
        └── app.js              # UI logic and event handling
```

## Key Files to Understand

| File | Purpose |
|------|---------|
| `backend/run.py` | Starts the server on http://0.0.0.0:8000 |
| `backend/app/main.py` | FastAPI app setup, CORS, static file serving |
| `backend/app/database.py` | SQLAlchemy engine and session management |
| `backend/app/models/todo.py` | Todo table definition with enums |
| `backend/app/services/todo_service.py` | Business logic for todos |
| `backend/app/api/routes/todos.py` | REST API endpoints |
| `frontend/index.html` | Frontend shell with static path `/static/` |
| `frontend/js/app.js` | DOM manipulation and API integration |

## Development Workflow

### 1. Start Backend

```bash
cd backend
source venv/bin/activate  # or .\venv\Scripts\activate on Windows
python run.py
```

Server runs at: **http://localhost:8000**

### 2. Access Frontend

- Full app: **http://localhost:8000**
- API docs: **http://localhost:8000/docs**
- Direct HTML: `frontend/index.html`

### 3. API Endpoints

```
GET    /api/todos                  # List all todos
POST   /api/todos                  # Create todo
GET    /api/todos/{id}             # Get todo
PUT    /api/todos/{id}             # Update todo
DELETE /api/todos/{id}             # Delete todo
PATCH  /api/todos/{id}/status      # Update status only
GET    /api/todos/stats            # Get stats
```

### 4. Make Changes

- **Backend**: Edit Python files, server auto-reloads
- **Frontend**: Edit HTML/CSS/JS, refresh browser
- **Database**: Auto-created on startup, delete `todo.db` to reset

### 5. Run Tests

```bash
cd backend
pytest tests/ -v
```

## Configuration

Edit `backend/.env`:

```
APP_NAME=Todo App          # Application display name
DEBUG=true/false           # Enable debug logging and verbose output
DATABASE_URL=sqlite:///./todo.db  # Database file location
```

## Common Tasks

### Reset Database
```bash
# Stop server (Ctrl+C)
rm backend/todo.db
# Restart server
```

### Run with Debug Logging
```
DEBUG=true python run.py
```

### Change Server Port
Edit `backend/run.py`, change `port=8000` to desired port

### Run a Single Test
```bash
pytest tests/test_todo_service.py::TestTodoService::test_create_todo -v
```

### Check Database
```bash
# macOS/Linux
sqlite3 backend/todo.db
> SELECT * FROM todos;
> .quit
```

## Deployment Checklist

- [ ] Set `DEBUG=false`
- [ ] Update `CORS allow_origins` for your domain
- [ ] Use `postgresql://...` for production database
- [ ] Use `gunicorn` instead of `uvicorn`
- [ ] Set up HTTPS/SSL
- [ ] Configure environment variables on hosting platform

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "No module named app" | Ensure you're in `backend/` directory |
| Port 8000 in use | Change `port` in `run.py` |
| CSS not loading | Access via `http://localhost:8000` not `file://` |
| Database not found | Check `backend/` has write permissions |
| Virtual env won't activate | Check PowerShell execution policy (Windows) |

## Learning Resources

- FastAPI docs: https://fastapi.tiangolo.com/
- SQLAlchemy docs: https://docs.sqlalchemy.org/
- Pydantic docs: https://docs.pydantic.dev/
- pytest docs: https://docs.pytest.org/

## Code Quality Tips

- Use type hints in Python
- Write tests for new features
- Keep services focused and small
- Follow PEP 8 style guidelines
- Use meaningful variable names

---

**Last Updated**: 2026-06-15
**Python Version**: 3.8+
**Status**: Production-ready
