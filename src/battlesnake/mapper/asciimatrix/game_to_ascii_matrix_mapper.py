"""Mappers for converting game state to ASCII matrix."""

from abc import ABC, abstractmethod
from typing import Set, Tuple

from ...entities import MoveRequest, AsciiMatrix
from ...coding.snake.snake_coding import SnakeCoding
from ...coding.palette.palette_coding import PaletteCoding


class GameToAsciiMatrixMapper(ABC):
    """Abstract base class for game to ASCII matrix mappers."""

    @abstractmethod
    def build_board_grid(self, move_request: MoveRequest) -> AsciiMatrix:
        """Build the board grid from a move request."""
        pass


class GameToBasicAsciiMatrixMapper(GameToAsciiMatrixMapper):
    """Basic ASCII matrix mapper without colors."""

    def __init__(self, coding: SnakeCoding):
        """Initialize with a snake coding."""
        self.coding = coding

    def build_board_grid(self, move_request: MoveRequest) -> AsciiMatrix:
        """Build the board grid from a move request."""
        board = move_request.board
        height = board.height
        width = board.width

        # Create grid
        grid = [[self.coding.get_empty() for _ in range(width)] for _ in range(height)]

        # Place food
        for food in board.food:
            grid[food.y][food.x] = self.coding.get_food()

        # Place hazards
        for hazard in board.hazards:
            grid[hazard.y][hazard.x] = self.coding.get_hazard()

        # Place snakes
        for snake in board.snakes:
            # Place body segments (last segment is tail)
            for i, point in enumerate(snake.body):
                if i == len(snake.body) - 1:
                    grid[point.y][point.x] = self.coding.get_snake_tail(snake.id)
                else:
                    grid[point.y][point.x] = self.coding.get_snake_body(snake.id)

            # Place head (overwrites tail position for single-segment snakes)
            grid[snake.head.y][snake.head.x] = self.coding.get_snake_head(snake.id)

        return AsciiMatrix(grid=grid)


class GameToColorfulAsciiMatrixMapper(GameToAsciiMatrixMapper):
    """Colorful ASCII matrix mapper with ANSI colors."""

    def __init__(self, coding: SnakeCoding, palette_coding: PaletteCoding):
        """Initialize with snake coding and palette coding."""
        self.coding = coding
        self.palette_coding = palette_coding

    def build_board_grid(self, move_request: MoveRequest) -> AsciiMatrix:
        """Build the board grid with colors from a move request."""
        board = move_request.board
        height = board.height
        width = board.width

        # Create grid
        grid = [[self.coding.get_empty() for _ in range(width)] for _ in range(height)]

        # Track processed cells to avoid color conflicts
        processed: Set[Tuple[int, int]] = set()

        # Place food
        for food in board.food:
            grid[food.y][food.x] = self.palette_coding.get_food(
                self.coding.get_food()
            )
            processed.add((food.x, food.y))

        # Place hazards
        for hazard in board.hazards:
            if (hazard.x, hazard.y) not in processed:
                grid[hazard.y][hazard.x] = self.palette_coding.get_hazard(
                    self.coding.get_hazard()
                )
                processed.add((hazard.x, hazard.y))

        # Place snakes
        for i, snake in enumerate(board.snakes):
            # Place body segments
            for j, point in enumerate(snake.body):
                if (point.x, point.y) not in processed:
                    if j == len(snake.body) - 1:
                        char = self.coding.get_snake_tail(snake.id)
                        grid[point.y][point.x] = self.palette_coding.get_snake(char, i)
                    else:
                        char = self.coding.get_snake_body(snake.id)
                        grid[point.y][point.x] = self.palette_coding.get_snake(char, i)
                    processed.add((point.x, point.y))

            # Place head
            if (snake.head.x, snake.head.y) not in processed:
                char = self.coding.get_snake_head(snake.id)
                grid[snake.head.y][snake.head.x] = self.palette_coding.get_snake(
                    char, i
                )
                processed.add((snake.head.x, snake.head.y))

        # Apply empty cell coloring
        for y in range(height):
            for x in range(width):
                if (x, y) not in processed:
                    grid[y][x] = self.palette_coding.get_empty(grid[y][x])

        return AsciiMatrix(grid=grid)
