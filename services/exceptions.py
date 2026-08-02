class ServiceError(Exception):
    """Base error for service."""
    pass

class TaskNotFound(ServiceError):
    def __init__(self, id: int):
        self.message = f"Task #{id} not found."
        super().__init__(self.message)

class AlreadyDone(ServiceError):
    def __init__(self, id: int):
        self.message = f"Task #{id} is already completed."
        super().__init__(self.message)

class TitleTaken(ServiceError):
    pass