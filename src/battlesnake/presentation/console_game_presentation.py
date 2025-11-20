"""Console game presentation implementation."""

from .game_presentation import GamePresentation
from ..entities import MoveRequest
from ..mapper.asciimatrix.game_to_ascii_matrix_mapper import GameToAsciiMatrixMapper
from ..mapper.asciimatrix.grid_decorator import GridDecorator
from ..mapper.stringifier.ascii_matrix_stringifier import AsciiMatrixStringifier


class ConsoleGamePresentation(GamePresentation):
    """Presents game states to the console."""

    def __init__(self, mapper: GameToAsciiMatrixMapper):
        """Initialize with an ASCII matrix mapper."""
        self.mapper = mapper
        self.decorator = GridDecorator()
        self.stringifier = AsciiMatrixStringifier()

    def execute(self, move_request: MoveRequest) -> None:
        """Execute the presentation of the game state."""
        # Build the grid
        matrix = self.mapper.build_board_grid(move_request)

        # Add labels
        decorated = self.decorator.execute(matrix)

        # Convert to string
        output = self.stringifier.stringify(decorated)

        # Print to console
        print(output)
