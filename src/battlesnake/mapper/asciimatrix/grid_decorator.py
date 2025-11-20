"""Grid decorator for adding labels to the ASCII matrix."""

from ...entities import AsciiMatrix


class GridDecorator:
    """Adds row and column labels to the grid."""

    def execute(self, matrix: AsciiMatrix) -> AsciiMatrix:
        """Add labels to the grid."""
        grid = matrix.grid
        height = len(grid)
        width = len(grid[0]) if grid else 0

        # Create new grid with labels
        new_grid = []

        # Add rows with Y-axis labels
        for y in range(height):
            row_label = str(y % 10)
            new_row = [row_label, " "] + grid[y]
            new_grid.append(new_row)

        # Add X-axis labels at the bottom
        x_labels = [" ", " "] + [str(x % 10) for x in range(width)]
        new_grid.append(x_labels)

        return AsciiMatrix(grid=new_grid)
