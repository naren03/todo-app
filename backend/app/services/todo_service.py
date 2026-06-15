from typing import Optional, List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.repositories.todo_repository import TodoRepository
from app.models.todo import Todo, Status, Priority
from app.schemas.todo import TodoCreate, TodoUpdate, TodoStats


class TodoService:
    """Service layer containing all business logic for Todo operations."""

    def __init__(self, db: Session) -> None:
        self._repo = TodoRepository(db)

    def get_todo(self, todo_id: int) -> Todo:
        todo = self._repo.get_by_id(todo_id)
        if todo is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Todo with id {todo_id} not found",
            )
        return todo

    def list_todos(
        self,
        filter_status: Optional[Status] = None,
        filter_priority: Optional[Priority] = None,
    ) -> List[Todo]:
        return self._repo.get_all(status=filter_status, priority=filter_priority)

    def create_todo(self, payload: TodoCreate) -> Todo:
        data = payload.model_dump()
        return self._repo.create(data)

    def update_todo(self, todo_id: int, payload: TodoUpdate) -> Todo:
        # Confirm it exists first
        self.get_todo(todo_id)

        # Only send fields that were explicitly set
        data = payload.model_dump(exclude_unset=True)
        if not data:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="No fields provided for update",
            )

        updated = self._repo.update(todo_id, data)
        if updated is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Todo with id {todo_id} not found",
            )
        return updated

    def set_todo_status(self, todo_id: int, new_status: Status) -> Todo:
        self.get_todo(todo_id)
        updated = self._repo.update_status(todo_id, new_status)
        if updated is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Todo with id {todo_id} not found",
            )
        return updated

    def delete_todo(self, todo_id: int) -> None:
        self.get_todo(todo_id)
        deleted = self._repo.delete(todo_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Todo with id {todo_id} not found",
            )

    def get_stats(self) -> TodoStats:
        raw = self._repo.get_stats()
        return TodoStats(**raw)
