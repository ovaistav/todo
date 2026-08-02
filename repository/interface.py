from domain import Todo
from abc import ABC, abstractmethod

class ITodoRepository(ABC):

    @abstractmethod
    def create(self, title: str, description: str | None = None) -> Todo:
        ...

    @abstractmethod
    def get_by_id(self, id: int) -> Todo:
        ...

    @abstractmethod
    def get_all(self, *, order_by: Todo.Fields = Todo.Fields.ID, desc: bool = True) -> list[Todo]:
        ...

    @abstractmethod
    def complete(self, id: int) -> Todo:
        ...

    @abstractmethod
    def delete(self, id: int) -> Todo:
        ...

    @abstractmethod
    def update(self, id: int, *, title: str | None = None, description: str | None = None) -> Todo:
        ...