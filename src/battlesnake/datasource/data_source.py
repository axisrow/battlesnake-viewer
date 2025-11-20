"""Abstract data source interfaces."""

from abc import ABC, abstractmethod
from typing import List

from ..entities import MoveRequest


class DataSource(ABC):
    """Abstract base class for data sources."""

    @abstractmethod
    def get_frames(self) -> List[MoveRequest]:
        """Get all game frames."""
        pass


class CacheProvider(ABC):
    """Abstract base class for cache providers."""

    @abstractmethod
    def save_to_cache(self, frames: List[MoveRequest]) -> None:
        """Save frames to cache."""
        pass

    @abstractmethod
    def load_from_cache(self) -> List[MoveRequest]:
        """Load frames from cache."""
        pass
