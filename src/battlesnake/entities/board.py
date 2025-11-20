"""Board entity representing the game board state."""

from dataclasses import dataclass
from typing import List

from .point import Point
from .snake import Snake


@dataclass(frozen=True)
class Board:
    """The game board containing all game state information."""

    height: int
    width: int
    food: List[Point]
    hazards: List[Point]
    snakes: List[Snake]
