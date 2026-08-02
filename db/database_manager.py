from .setup import db 
from typing import ContextManager, List, Any
from .interface import IDatabaseManager

class DatabaseManager(IDatabaseManager):
    def __init__(self):
        self._db = db

    def atomic(self) -> ContextManager:
        return self._db.atomic()

    def connect(self):
        if self._db.is_closed():
            self._db.connect()

    def disconnect(self):
        if not self._db.is_closed():
            self._db.close()

    def create_tables(self, models: List[Any]):
        self._db.create_tables(models)