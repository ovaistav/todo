import sys
from db import DatabaseManager
from models import TodoModel
from repository import PeeweeTodoRepository
from services.todo_service import TodoService
from ui import TodoController, TodoView


def main():
    # 1. Single Instance of Database Manager
    db_manager = DatabaseManager()

    try:
        db_manager.connect()
        db_manager.create_tables([TodoModel])
    except Exception as e:
        print(f"Error: Database initialization failed: {e}")
        sys.exit(1)

    repo = PeeweeTodoRepository(database_manager=db_manager)
    service = TodoService(repo=repo, database_manager=db_manager)
    
    view = TodoView()
    controller = TodoController(view=view, service=service)


    try:
        view.mainloop()
    except KeyboardInterrupt:
        pass
    finally:
        db_manager.disconnect()

if __name__ == "__main__":
    main()