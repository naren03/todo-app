import pytest
from fastapi import HTTPException

from app.services.todo_service import TodoService
from app.schemas.todo import TodoCreate, TodoUpdate
from app.models.todo import Priority, Status


# ── Helpers ────────────────────────────────────────────────────────

def make_service(db_session):
    return TodoService(db_session)


def create_sample(service, title="Buy milk", priority="medium", status="pending"):
    payload = TodoCreate(title=title, priority=priority, status=status)
    return service.create_todo(payload)


# ── Tests: create ──────────────────────────────────────────────────

def test_create_todo(db_session):
    svc = make_service(db_session)
    todo = create_sample(svc, title="Test task")
    assert todo.id is not None
    assert todo.title == "Test task"
    assert todo.priority == Priority.medium
    assert todo.status == Status.pending


def test_create_todo_with_all_fields(db_session):
    from datetime import date
    svc = make_service(db_session)
    payload = TodoCreate(
        title="Full task",
        description="A description",
        priority=Priority.high,
        status=Status.in_progress,
        due_date=date(2099, 12, 31),
    )
    todo = svc.create_todo(payload)
    assert todo.description == "A description"
    assert todo.priority == Priority.high
    assert todo.due_date == date(2099, 12, 31)


def test_create_todo_blank_title_rejected():
    with pytest.raises(Exception):
        TodoCreate(title="   ")


# ── Tests: read ────────────────────────────────────────────────────

def test_get_todo(db_session):
    svc = make_service(db_session)
    created = create_sample(svc)
    fetched = svc.get_todo(created.id)
    assert fetched.id == created.id
    assert fetched.title == created.title


def test_get_todo_not_found(db_session):
    svc = make_service(db_session)
    with pytest.raises(HTTPException) as exc_info:
        svc.get_todo(9999)
    assert exc_info.value.status_code == 404


def test_list_todos(db_session):
    svc = make_service(db_session)
    create_sample(svc, title="Task A")
    create_sample(svc, title="Task B")
    todos = svc.list_todos()
    assert len(todos) == 2


def test_list_todos_filter_by_status(db_session):
    svc = make_service(db_session)
    create_sample(svc, title="Pending task", status="pending")
    create_sample(svc, title="Done task", status="completed")
    pending = svc.list_todos(filter_status=Status.pending)
    assert all(t.status == Status.pending for t in pending)
    assert len(pending) == 1


def test_list_todos_filter_by_priority(db_session):
    svc = make_service(db_session)
    create_sample(svc, title="High task", priority="high")
    create_sample(svc, title="Low task", priority="low")
    high = svc.list_todos(filter_priority=Priority.high)
    assert len(high) == 1
    assert high[0].priority == Priority.high


# ── Tests: update ──────────────────────────────────────────────────

def test_update_todo(db_session):
    svc = make_service(db_session)
    todo = create_sample(svc, title="Original")
    updated = svc.update_todo(todo.id, TodoUpdate(title="Updated"))
    assert updated.title == "Updated"


def test_update_todo_not_found(db_session):
    svc = make_service(db_session)
    with pytest.raises(HTTPException) as exc_info:
        svc.update_todo(9999, TodoUpdate(title="X"))
    assert exc_info.value.status_code == 404


def test_update_empty_payload_rejected(db_session):
    svc = make_service(db_session)
    todo = create_sample(svc)
    with pytest.raises(HTTPException) as exc_info:
        svc.update_todo(todo.id, TodoUpdate())
    assert exc_info.value.status_code == 422


# ── Tests: status ──────────────────────────────────────────────────

def test_set_todo_status(db_session):
    svc = make_service(db_session)
    todo = create_sample(svc)
    assert todo.status == Status.pending
    updated = svc.set_todo_status(todo.id, Status.completed)
    assert updated.status == Status.completed


def test_set_status_not_found(db_session):
    svc = make_service(db_session)
    with pytest.raises(HTTPException) as exc_info:
        svc.set_todo_status(9999, Status.completed)
    assert exc_info.value.status_code == 404


# ── Tests: delete ──────────────────────────────────────────────────

def test_delete_todo(db_session):
    svc = make_service(db_session)
    todo = create_sample(svc)
    svc.delete_todo(todo.id)
    with pytest.raises(HTTPException):
        svc.get_todo(todo.id)


def test_delete_not_found(db_session):
    svc = make_service(db_session)
    with pytest.raises(HTTPException) as exc_info:
        svc.delete_todo(9999)
    assert exc_info.value.status_code == 404


# ── Tests: stats ───────────────────────────────────────────────────

def test_stats_empty(db_session):
    svc = make_service(db_session)
    stats = svc.get_stats()
    assert stats.total == 0
    assert stats.pending == 0
    assert stats.completed == 0


def test_stats_counts(db_session):
    svc = make_service(db_session)
    create_sample(svc, title="P1", status="pending")
    create_sample(svc, title="P2", status="pending")
    create_sample(svc, title="C1", status="completed")
    create_sample(svc, title="H1", priority="high", status="pending")
    stats = svc.get_stats()
    assert stats.total == 4
    assert stats.pending == 3
    assert stats.completed == 1
    assert stats.high_priority == 1
