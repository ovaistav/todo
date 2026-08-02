from collections.abc import Iterable
from domain import Todo, BulkResult
from repository.interface import ITodoRepository
from repository.exceptions import NotFound, Duplicate, RepoError
from db.interface import IDatabaseManager
from services.interface import ITodoService
from services.exceptions import TaskNotFound, AlreadyDone, TitleTaken, ServiceError

class TodoService(ITodoService):

    def __init__(self, repo: ITodoRepository, database_manager: IDatabaseManager):
        self.repo = repo
        self.database_manager = database_manager

    def create(self, title: str, description: str | None = None) -> Todo:
        try:
            return self.repo.create(title=title, description=description)
        except Duplicate:
            raise TitleTaken(f"Title '{title}' is already in use.")
        except RepoError as e:
            raise ServiceError(str(e))

    def get_by_id(self, id: int) -> Todo:
        try:
            return self.repo.get_by_id(id)
        except NotFound:
            raise TaskNotFound(id)

    def get_all(self, order_by: str = "-id") -> list[Todo]:
        descending = order_by.startswith("-")
        field_name = order_by.lstrip("-")

        mapping = {
            "id": Todo.Fields.ID,
            "title": Todo.Fields.TITLE,
            "description": Todo.Fields.DESCRIPTION,
            "completed": Todo.Fields.COMPLETED,
            "created": Todo.Fields.CREATED,
            "updated": Todo.Fields.UPDATED,
        }

        sort_key = mapping.get(field_name, Todo.Fields.ID)
        return self.repo.get_all(order_by=sort_key, desc=descending)

    def complete(self, id: int) -> Todo:
        try:
            task = self.repo.get_by_id(id)
            if task.is_completed:
                raise AlreadyDone(id)
            return self.repo.complete(id)
        except NotFound:
            raise TaskNotFound(id)

    def complete_many(self, ids: Iterable[int]) -> BulkResult[Todo]:
        id_list = list(ids)
        success_items = []
        failure_items = []
        errors = {}

        with self.database_manager.atomic():
            for task_id in id_list:
                try:
                    task = self.repo.get_by_id(task_id)
                    if task.is_completed:
                        failure_items.append(task_id)
                        errors[task_id] = f"Task #{task_id} already done."
                        continue

                    completed_task = self.repo.complete(task_id)
                    success_items.append(completed_task)

                except NotFound:
                    failure_items.append(task_id)
                    errors[task_id] = "Task not found."
                except RepoError as e:
                    failure_items.append(task_id)
                    errors[task_id] = str(e)

        return BulkResult(
            total=len(id_list),
            success_items=success_items,
            failure_items=failure_items,
            errors=errors
        )

    def delete(self, id: int) -> Todo:
        try:
            return self.repo.delete(id)
        except NotFound:
            raise TaskNotFound(id)

    def delete_many(self, ids: Iterable[int]) -> BulkResult[Todo]:
        id_list = list(ids)
        success_items: list[Todo] = []
        failure_items: list[int] = []
        errors: dict[int, str] = {}

        with self.database_manager.atomic():
            for task_id in id_list:
                try:
                    deleted_task = self.repo.delete(task_id)
                    success_items.append(deleted_task)
                    
                except NotFound:
                    failure_items.append(task_id)
                    errors[task_id] = "Task not found."
                except RepoError as e:
                    failure_items.append(task_id)
                    errors[task_id] = str(e)

        return BulkResult(
            total=len(id_list),
            success_items=success_items,
            failure_items=failure_items,
            errors=errors
        )

    def update(self, id: int, *, title: str | None = None, description: str | None = None) -> Todo:
        try:
            return self.repo.update(id, title=title, description=description)
        except NotFound:
            raise TaskNotFound(id)
        except Duplicate:
            raise TitleTaken(f"Title '{title}' is already taken.")