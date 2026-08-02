from peewee import DoesNotExist, IntegrityError
from domain import Todo
from repository.interface import ITodoRepository
from repository.exceptions import NotFound, Duplicate, RepoError
from db.interface import IDatabaseManager
from models import TodoModel

class PeeweeTodoRepository(ITodoRepository):

    def __init__(self, database_manager: IDatabaseManager):
        self.db_manager = database_manager

    def create(self, title: str, description: str | None = None) -> Todo:
        try:
            record = TodoModel.create(title=title, description=description)
            return record.to_dto()
        except IntegrityError:
            raise Duplicate(f"Title '{title}' already exists.")
        except Exception as e:
            raise RepoError(str(e))

    def get_by_id(self, id: int) -> Todo:
        try:
            record = TodoModel.get_by_id(id)
            return record.to_dto()
        except DoesNotExist:
            raise NotFound(id)

    def get_all(self, *, order_by: Todo.Fields = Todo.Fields.ID, desc: bool = True) -> list[Todo]:
        db_field = getattr(TodoModel, order_by.value)
        
        query = TodoModel.select()
        if desc:
            query = query.order_by(db_field.desc())
        else:
            query = query.order_by(db_field.asc())
            
        return [record.to_dto() for record in query]

    def complete(self, id: int) -> Todo:
        try:
            with self.db_manager.atomic():
                record = TodoModel.get_by_id(id)
                record.is_completed = True
                record.save()
                return record.to_dto()
        except DoesNotExist:
            raise NotFound(id)

    def delete(self, id: int) -> Todo:
        try:
            with self.db_manager.atomic():
                record = TodoModel.get_by_id(id)
                data = record.to_dto()
                record.delete_instance()
                return data
        except DoesNotExist:
            raise NotFound(id)

    def update(self, id: int, *, title: str | None = None, description: str | None = None) -> Todo:
        try:
            with self.db_manager.atomic():
                record = TodoModel.get_by_id(id)
                
                if title is not None:
                    record.title = title
                if description is not None:
                    record.description = description
                
                record.save()
                return record.to_dto()
        except DoesNotExist:
            raise NotFound(id)
        except IntegrityError:
            raise Duplicate(f"New title '{title}' already exists.")