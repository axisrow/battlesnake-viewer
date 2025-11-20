"""Abstract base class for palette coding."""

from abc import ABC, abstractmethod


class PaletteCoding(ABC):
    """Abstract base class for applying colors to characters."""

    @abstractmethod
    def get_empty(self, char: str) -> str:
        """Get the colored character for an empty cell."""
        pass

    @abstractmethod
    def get_food(self, char: str) -> str:
        """Get the colored character for food."""
        pass

    @abstractmethod
    def get_hazard(self, char: str) -> str:
        """Get the colored character for a hazard."""
        pass

    @abstractmethod
    def get_snake(self, char: str, snake_index: int) -> str:
        """Get the colored character for a snake."""
        pass
