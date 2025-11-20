"""Snake entity representing a snake in the game."""

from dataclasses import dataclass
from typing import List

from .point import Point


@dataclass(frozen=True)
class Snake:
    """A snake in the Battlesnake game."""

    id: str
    body: List[Point]
    head: Point
