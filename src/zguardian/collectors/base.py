"""Safe collector interface; implementations must declare scope and failures."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class CollectionResult(Generic[T]):
    items: tuple[T, ...]
    errors: tuple[str, ...] = ()


class Collector(ABC, Generic[T]):
    """A collector that gathers a narrowly scoped type of evidence."""

    name: str
    read_only: bool = True

    @abstractmethod
    def collect(self) -> CollectionResult[T]:
        """Collect evidence without modifying the host."""
