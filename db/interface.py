from abc import ABC, abstractmethod
from typing import ContextManager, List, Any

class IDatabaseManager(ABC):
    @abstractmethod
    def atomic(self) -> ContextManager:
        ...

    @abstractmethod
    def connect(self) -> None:
        ...

    @abstractmethod
    def disconnect(self) -> None:
        ...

    @abstractmethod
    def create_tables(self, models: List[Any]):
        ...