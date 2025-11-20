"""Abstract base class for snake coding strategies."""

from abc import ABC, abstractmethod


class SnakeCoding(ABC):
    """Abstract base class for encoding game elements as characters."""

    @abstractmethod
    def get_empty(self) -> str:
        """Get the character for an empty cell."""
        pass

    @abstractmethod
    def get_food(self) -> str:
        """Get the character for food."""
        pass

    @abstractmethod
    def get_hazard(self) -> str:
        """Get the character for a hazard."""
        pass

    @abstractmethod
    def get_snake_head(self, snake_id: str) -> str:
        """Get the character for a snake head."""
        pass

    @abstractmethod
    def get_snake_body(self, snake_id: str) -> str:
        """Get the character for a snake body segment."""
        pass

    @abstractmethod
    def get_snake_tail(self, snake_id: str) -> str:
        """Get the character for a snake tail."""
        pass
