"""MoveRequest entity representing a game state at a specific turn."""

from dataclasses import dataclass

from .board import Board
from .snake import Snake


@dataclass(frozen=True)
class MoveRequest:
    """A game state at a specific turn."""

    turn: int
    board: Board
    you: Snake
