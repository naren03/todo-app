from typing import Optional, List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.todo_service import TodoService
from app.schemas.todo import (
    TodoCreate,
    TodoUpdate,
    TodoResponse,
    TodoStatusUpdate,
    TodoStats,
)
from app.models.todo import Status, Priority

router = APIRouter(prefix="/api/todos", tags=["todos"])


def get_service(db: Session = Depends(get_db)) -> TodoService:
    return TodoService(db)


@router.get("/stats", response_model=TodoStats)
def get_stats(service: TodoService = Depends(get_service)):
    """Return aggregate statistics for all todos."""
    return service.get_stats()


@router.get("", response_model=List[TodoResponse])
def list_todos(
    filter_status: Optional[Status] = None,
    filter_priority: Optional[Priority] = None,
    service: TodoService = Depends(get_service),
):
    """List todos with optional filters by status and/or priority."""
    return service.list_todos(
        filter_status=filter_status, filter_priority=filter_priority
    )


@router.post("", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(payload: TodoCreate, service: TodoService = Depends(get_service)):
    """Create a new todo."""
    return service.create_todo(payload)


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, service: TodoService = Depends(get_service)):
    """Get a single todo by id."""
    return service.get_todo(todo_id)


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: int,
    payload: TodoUpdate,
    service: TodoService = Depends(get_service),
):
    """Full or partial update of a todo."""
    return service.update_todo(todo_id, payload)


@router.patch("/{todo_id}/status", response_model=TodoResponse)
def update_status(
    todo_id: int,
    payload: TodoStatusUpdate,
    service: TodoService = Depends(get_service),
):
    """Update only the status of a todo."""
    return service.set_todo_status(todo_id, payload.status)


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int, service: TodoService = Depends(get_service)):
    """Delete a todo by id."""
    service.delete_todo(todo_id)
