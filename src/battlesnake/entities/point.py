"""Point entity representing a coordinate on the game board."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    """A coordinate point on the Battlesnake board."""

    x: int
    y: int
