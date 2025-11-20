"""Mapper for converting engine events to game format."""

from typing import List

from ...entities import MoveRequest, Board, Snake, Point
from ...entities.engine import EngineEventFrameData, EngineEventSnake


class EngineEventToGameMapper:
    """Maps engine event data to game MoveRequest format."""

    def map_to_game(
        self, frame_data: EngineEventFrameData, width: int, height: int
    ) -> MoveRequest:
        """Convert engine frame data to MoveRequest."""
        # Filter out dead snakes
        alive_snakes = [s for s in frame_data.Snakes if s.Death is None]

        # Convert snakes
        snakes = [self._convert_snake(s) for s in alive_snakes]

        # Create board
        board = Board(
            height=height,
            width=width,
            food=[Point(x=p.X, y=p.Y) for p in frame_data.Food],
            hazards=[Point(x=p.X, y=p.Y) for p in frame_data.Hazards],
            snakes=snakes,
        )

        # Set "you" as first alive snake
        you = snakes[0] if snakes else Snake(id="", body=[], head=Point(x=0, y=0))

        return MoveRequest(turn=frame_data.Turn, board=board, you=you)

    def _convert_snake(self, engine_snake: EngineEventSnake) -> Snake:
        """Convert an engine snake to game snake."""
        body = [Point(x=p.X, y=p.Y) for p in engine_snake.Body]
        head = body[0] if body else Point(x=0, y=0)

        return Snake(id=engine_snake.ID, body=body, head=head)
