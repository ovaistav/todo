from domain import Todo
from peewee import *
from db import db
from datetime import datetime

class BaseModel(Model):

    class Meta:
        database = db


class TodoModel(BaseModel):
    title = CharField(max_length=200, unique=True)
    description = TextField(null=True)
    is_completed = BooleanField(default=False)
    created = DateTimeField(default=datetime.now)
    updated = DateTimeField(default=datetime.now)

    def save(self, *args, **kwargs):
        self.updated = datetime.now()
        return super().save(*args, **kwargs)

    def to_dto(self) -> Todo:
        return Todo(
                    id=self.id,
                    title=self.title,
                    description=self.description,
                    is_completed=self.is_completed,
                    created=self.created,
                    updated=self.updated
                    )


    