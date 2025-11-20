"""ASCII coding implementation using UTF-8 characters."""

from .snake_coding import SnakeCoding


class AsciiCoding(SnakeCoding):
    """Fixed character representation for game elements."""

    def get_empty(self) -> str:
        """Get the character for an empty cell."""
        return "·"

    def get_food(self) -> str:
        """Get the character for food."""
        return "●"

    def get_hazard(self) -> str:
        """Get the character for a hazard."""
        return "#"

    def get_snake_head(self, snake_id: str) -> str:
        """Get the character for a snake head."""
        return "◙"

    def get_snake_body(self, snake_id: str) -> str:
        """Get the character for a snake body segment."""
        return "◼"

    def get_snake_tail(self, snake_id: str) -> str:
        """Get the character for a snake tail."""
        return "▪"
