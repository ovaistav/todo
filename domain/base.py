from dataclasses import dataclass, field
from typing import Generic, TypeVar

T = TypeVar('T')

@dataclass(frozen=True)
class BulkResult(Generic[T]):
    total: int
    success_items: list[T] = field(default_factory=list)
    failure_items: list[T] = field(default_factory=list)
    errors: dict[T, str] = field(default_factory=dict)

    @property
    def success_count(self) -> int:
        return len(self.success_items)

    @property
    def failure_count(self) -> int:
        return len(self.failure_items)