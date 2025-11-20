"""Stringifier for converting ASCII matrix to string representation."""

from ...entities import AsciiMatrix


class AsciiMatrixStringifier:
    """Converts an ASCII matrix to a string."""

    @staticmethod
    def stringify(matrix: AsciiMatrix) -> str:
        """Convert the matrix to a string with reversed Y-axis."""
        grid = matrix.grid
        lines = []

        # Reverse Y-axis iteration (Battlesnake origin is bottom-left)
        for row in reversed(grid):
            lines.append("".join(row))

        return "\n".join(lines)
