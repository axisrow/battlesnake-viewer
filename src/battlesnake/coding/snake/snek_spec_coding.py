"""Snek-Spec coding implementation."""

from dataclasses import dataclass
from typing import Dict

from .snake_coding import SnakeCoding


@dataclass
class SnakeCharCodes:
    """Character codes for a snake in Snek-Spec format."""

    body_char: str
    head_char: str
    tail_char: str


class SnekSpecCoding(SnakeCoding):
    """Snek-Spec representation using dynamic character allocation."""

    def __init__(self):
        """Initialize with empty snake tracking."""
        self.snake_chars: Dict[str, SnakeCharCodes] = {}
        self.next_char_code = ord("s")

    def get_empty(self) -> str:
        """Get the character for an empty cell."""
        return "-"

    def get_food(self) -> str:
        """Get the character for food."""
        return "0"

    def get_hazard(self) -> str:
        """Get the character for a hazard."""
        return "/"

    def get_snake_head(self, snake_id: str) -> str:
        """Get the character for a snake head."""
        return self._get_or_allocate_snake_chars(snake_id).head_char

    def get_snake_body(self, snake_id: str) -> str:
        """Get the character for a snake body segment."""
        return self._get_or_allocate_snake_chars(snake_id).body_char

    def get_snake_tail(self, snake_id: str) -> str:
        """Get the character for a snake tail."""
        return self._get_or_allocate_snake_chars(snake_id).tail_char

    def _get_or_allocate_snake_chars(self, snake_id: str) -> SnakeCharCodes:
        """Get or allocate character codes for a snake."""
        if snake_id not in self.snake_chars:
            # Allocate new character
            body_lower = chr(self.next_char_code)
            head_upper = body_lower.upper()
            tail_upper = head_upper

            self.snake_chars[snake_id] = SnakeCharCodes(
                body_char=body_lower, head_char=head_upper, tail_char=tail_upper
            )

            # Move to next character (wrap from 'z' to 'a')
            self.next_char_code += 1
            if self.next_char_code > ord("z"):
                self.next_char_code = ord("a")

        return self.snake_chars[snake_id]
