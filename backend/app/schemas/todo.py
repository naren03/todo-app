from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, Field, field_validator
from app.models.todo import Priority, Status


class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, description="Todo title")
    description: Optional[str] = Field(None, description="Optional description")
    priority: Priority = Field(Priority.medium, description="Priority level")
    status: Status = Field(Status.pending, description="Current status")
    due_date: Optional[date] = Field(None, description="Optional due date")

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Title must not be blank")
        return v.strip()


class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    priority: Optional[Priority] = None
    status: Optional[Status] = None
    due_date: Optional[date] = None

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and not v.strip():
            raise ValueError("Title must not be blank")
        return v.strip() if v else v


class TodoStatusUpdate(BaseModel):
    status: Status = Field(..., description="New status value")


class TodoResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    priority: Priority
    status: Status
    due_date: Optional[date]
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class TodoStats(BaseModel):
    total: int
    pending: int
    in_progress: int
    completed: int
    high_priority: int
    overdue: int
