"""Factory for creating snake coding instances."""

from .snake_coding import SnakeCoding
from .ascii_coding import AsciiCoding
from .snek_spec_coding import SnekSpecCoding


class SnakeCodingFactory:
    """Factory for creating snake coding instances."""

    @staticmethod
    def create(format_name: str) -> SnakeCoding:
        """Create a snake coding instance based on format name."""
        format_name = format_name.lower()

        if format_name == "ascii":
            return AsciiCoding()
        elif format_name == "snek":
            return SnekSpecCoding()
        else:
            raise ValueError(f"Unknown format: {format_name}")
