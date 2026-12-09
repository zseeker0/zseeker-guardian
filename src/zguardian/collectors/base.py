"""Safe collector interface; implementations must declare scope and failures."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CollectionResult[T]:
    items: tuple[T, ...]
    errors: tuple[str, ...] = ()


class Collector[T](ABC):
    """A collector that gathers a narrowly scoped type of evidence."""

    name: str
    read_only: bool = True

    @abstractmethod
    def collect(self) -> CollectionResult[T]:
        """Collect evidence without modifying the host."""
