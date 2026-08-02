from abc import ABC, abstractmethod
from domain import Todo, BulkResult
from collections.abc import Iterable


class ITodoService(ABC):

    @abstractmethod
    def create(self, title: str, description: str | None = None) -> Todo:
        ...

    @abstractmethod
    def get_by_id(self, id: int) -> Todo:
        ...

    @abstractmethod
    def get_all(self, order_by: str = "-id") -> list[Todo]:
        ...

    @abstractmethod
    def complete(self, id: int) -> Todo:
        ...

    @abstractmethod
    def complete_many(self, ids: Iterable[int]) -> BulkResult[Todo]:
        ...

    @abstractmethod
    def delete(self, id: int) -> Todo:
        ...

    @abstractmethod
    def delete_many(self, ids: Iterable[int]) -> BulkResult[Todo]:
        ...

    @abstractmethod
    def update(self, id: int, *, title: str | None = None, description: str | None = None) -> Todo:
        ...