"""AsciiMatrix entity for grid representation."""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class AsciiMatrix:
    """A 2D grid of strings representing the game board."""

    grid: List[List[str]]
