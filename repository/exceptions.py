class RepoError(Exception):
    """Base error for repository."""
    pass

class NotFound(RepoError):
    """Raised when an ID is not found."""
    def __init__(self, id: int):
        self.message = f"ID {id} not found in database."
        super().__init__(self.message)

class Duplicate(RepoError):
    """Raised when data already exists."""
    pass