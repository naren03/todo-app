from datetime import datetime
from typing import Optional, List, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.repositories.base import BaseRepository
from app.models.todo import Todo, Priority, Status


class TodoRepository(BaseRepository[Todo]):
    """Repository handling all database operations for Todo entities."""

    def __init__(self, db: Session) -> None:
        super().__init__(Todo, db)

    def get_by_id(self, record_id: int) -> Optional[Todo]:
        return self.db.query(Todo).filter(Todo.id == record_id).first()

    def get_all(self, **filters: Any) -> List[Todo]:
        query = self.db.query(Todo)

        status: Optional[Status] = filters.get("status")
        priority: Optional[Priority] = filters.get("priority")

        conditions = []
        if status is not None:
            conditions.append(Todo.status == status)
        if priority is not None:
            conditions.append(Todo.priority == priority)

        if conditions:
            query = query.filter(and_(*conditions))

        return query.order_by(Todo.created_at.desc()).all()

    def create(self, data: dict) -> Todo:
        todo = Todo(**data)
        return self._save(todo)

    def update(self, record_id: int, data: dict) -> Optional[Todo]:
        todo = self.get_by_id(record_id)
        if todo is None:
            return None

        for field, value in data.items():
            if hasattr(todo, field):
                setattr(todo, field, value)

        todo.updated_at = datetime.utcnow()
        return self._save(todo)

    def delete(self, record_id: int) -> bool:
        todo = self.get_by_id(record_id)
        if todo is None:
            return False
        self.db.delete(todo)
        self.db.commit()
        return True

    def update_status(self, record_id: int, status: Status) -> Optional[Todo]:
        todo = self.get_by_id(record_id)
        if todo is None:
            return None
        todo.status = status
        todo.updated_at = datetime.utcnow()
        return self._save(todo)

    def get_stats(self) -> dict:
        from datetime import date

        all_todos = self.db.query(Todo).all()
        today = date.today()

        total = len(all_todos)
        pending = sum(1 for t in all_todos if t.status == Status.pending)
        in_progress = sum(1 for t in all_todos if t.status == Status.in_progress)
        completed = sum(1 for t in all_todos if t.status == Status.completed)
        high_priority = sum(1 for t in all_todos if t.priority == Priority.high)
        overdue = sum(
            1
            for t in all_todos
            if t.due_date is not None
            and t.due_date < today
            and t.status != Status.completed
        )

        return {
            "total": total,
            "pending": pending,
            "in_progress": in_progress,
            "completed": completed,
            "high_priority": high_priority,
            "overdue": overdue,
        }
