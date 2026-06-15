from abc import ABC, abstractmethod
from typing import Generic, TypeVar, Optional, List, Any
from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(ABC, Generic[ModelType]):
    """Abstract base repository defining the generic CRUD interface."""

    def __init__(self, model: type[ModelType], db: Session) -> None:
        self.model = model
        self.db = db

    @abstractmethod
    def get_by_id(self, record_id: int) -> Optional[ModelType]:
        raise NotImplementedError

    @abstractmethod
    def get_all(self, **filters: Any) -> List[ModelType]:
        raise NotImplementedError

    @abstractmethod
    def create(self, data: dict) -> ModelType:
        raise NotImplementedError

    @abstractmethod
    def update(self, record_id: int, data: dict) -> Optional[ModelType]:
        raise NotImplementedError

    @abstractmethod
    def delete(self, record_id: int) -> bool:
        raise NotImplementedError

    def _save(self, instance: ModelType) -> ModelType:
        self.db.add(instance)
        self.db.commit()
        self.db.refresh(instance)
        return instance
