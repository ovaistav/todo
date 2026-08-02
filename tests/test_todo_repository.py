import unittest
from unittest.mock import MagicMock
from peewee import SqliteDatabase
from models import TodoModel
from repository import PeeweeTodoRepository
from repository.exceptions import NotFound, Duplicate

class TestPeeweeTodoRepository(unittest.TestCase):
    def setUp(self):
        self.test_db = SqliteDatabase(':memory:')
        TodoModel.bind(self.test_db, bind_refs=False, bind_backrefs=False)
        self.test_db.connect()
        self.test_db.create_tables([TodoModel])
        
        self.mock_db_manager = MagicMock()
        self.mock_db_manager.atomic.return_value.__enter__ = MagicMock()
        self.mock_db_manager.atomic.return_value.__exit__ = MagicMock()
        
        self.repo = PeeweeTodoRepository(self.mock_db_manager)

    def tearDown(self):
        self.test_db.drop_tables([TodoModel])
        self.test_db.close()

    def test_create_todo(self):
        todo = self.repo.create(title="Task 1", description="Description")
        self.assertEqual(todo.title, "Task 1")
        self.assertFalse(todo.is_completed)

    def test_create_duplicate_title_raises_error(self):
        self.repo.create(title="Unique")
        with self.assertRaises(Duplicate):
            self.repo.create(title="Unique")

    def test_get_by_id_not_found(self):
        with self.assertRaises(NotFound):
            self.repo.get_by_id(999)

    def test_complete_todo(self):
        todo = self.repo.create(title="Work")
        completed_todo = self.repo.complete(todo.id)
        self.assertTrue(completed_todo.is_completed)

    def test_delete_todo(self):
        todo = self.repo.create(title="Delete Me")
        self.repo.delete(todo.id)
        with self.assertRaises(NotFound):
            self.repo.get_by_id(todo.id)