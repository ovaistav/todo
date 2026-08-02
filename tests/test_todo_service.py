import unittest
from unittest.mock import MagicMock
from services import TodoService
from domain import Todo
from repository.exceptions import NotFound, Duplicate
from services.exceptions import TaskNotFound, TitleTaken, AlreadyDone
from datetime import datetime

class TestTodoService(unittest.TestCase):
    def setUp(self):
        self.mock_repo = MagicMock()
        self.mock_db_manager = MagicMock()
        self.mock_db_manager.atomic.return_value.__enter__ = MagicMock()
        self.mock_db_manager.atomic.return_value.__exit__ = MagicMock()
        
        self.service = TodoService(self.mock_repo, self.mock_db_manager)

    def test_create_mapping_exception(self):
        self.mock_repo.create.side_effect = Duplicate("Error")
        with self.assertRaises(TitleTaken):
            self.service.create(title="Test")

    def test_complete_logic_already_done(self):
        mock_todo = Todo(1, "Title", None, True, datetime.now(), datetime.now())
        self.mock_repo.get_by_id.return_value = mock_todo
        
        with self.assertRaises(AlreadyDone):
            self.service.complete(1)

    def test_get_all_sorting_logic(self):
        self.service.get_all(order_by="-title")
        self.mock_repo.get_all.assert_called_once_with(
            order_by=Todo.Fields.TITLE, 
            desc=True
        )

    def test_complete_many_partial_failure(self):
        t1 = Todo(1, "T1", None, False, datetime.now(), datetime.now())
        
        def mock_get(id):
            if id == 1: return t1
            raise NotFound(id)

        self.mock_repo.get_by_id.side_effect = mock_get
        self.mock_repo.complete.return_value = t1

        result = self.service.complete_many([1, 2])

        self.assertEqual(result.total, 2)
        self.assertEqual(len(result.success_items), 1)
        self.assertEqual(len(result.failure_items), 1)
        self.assertIn(2, result.failure_items)
        self.assertEqual(result.errors[2], "Task not found.")

if __name__ == '__main__':
    unittest.main()