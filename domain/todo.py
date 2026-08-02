from dataclasses import dataclass
from datetime import datetime
from enum import Enum

@dataclass(frozen=True)
class Todo:
    id: int
    title: str
    description: str | None
    is_completed: bool
    created: datetime
    updated: datetime

    class Fields(Enum):
        ID = 'id'
        TITLE = "title"
        DESCRIPTION = "description" 
        COMPLETED = "is_completed"
        CREATED = "created"
        UPDATED = "updated"
