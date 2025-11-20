"""Abstract base class for game presentation."""

from abc import ABC, abstractmethod

from ..entities import MoveRequest


class GamePresentation(ABC):
    """Abstract base class for presenting game states."""

    @abstractmethod
    def execute(self, move_request: MoveRequest) -> None:
        """Execute the presentation of the game state."""
        pass
