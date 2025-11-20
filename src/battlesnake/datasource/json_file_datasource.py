"""JSON file data source implementation."""

import json
from pathlib import Path
from typing import List

from .data_source import DataSource, CacheProvider
from ..entities import MoveRequest, Board, Snake, Point


class JsonFileDataSource(DataSource, CacheProvider):
    """Data source that reads game states from JSON files."""

    def __init__(self, file_path: str):
        """Initialize with a file path."""
        self.file_path = Path(file_path)

    def get_frames(self) -> List[MoveRequest]:
        """Read frames from the JSON file."""
        return self.load_from_cache()

    def load_from_cache(self) -> List[MoveRequest]:
        """Load frames from the JSON file."""
        frames = []
        with open(self.file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                data = json.loads(line)
                frames.append(self._parse_move_request(data))
        return frames

    def save_to_cache(self, frames: List[MoveRequest]) -> None:
        """Save frames to the JSON file."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as f:
            for frame in frames:
                json.dump(self._move_request_to_dict(frame), f)
                f.write("\n")

    def _parse_move_request(self, data: dict) -> MoveRequest:
        """Parse a MoveRequest from a dictionary."""
        board_data = data["board"]
        you_data = data["you"]

        board = Board(
            height=board_data["height"],
            width=board_data["width"],
            food=[Point(**p) for p in board_data.get("food", [])],
            hazards=[Point(**p) for p in board_data.get("hazards", [])],
            snakes=[
                Snake(
                    id=s["id"],
                    body=[Point(**p) for p in s["body"]],
                    head=Point(**s["head"]),
                )
                for s in board_data.get("snakes", [])
            ],
        )

        you = Snake(
            id=you_data["id"],
            body=[Point(**p) for p in you_data["body"]],
            head=Point(**you_data["head"]),
        )

        return MoveRequest(turn=data["turn"], board=board, you=you)

    def _move_request_to_dict(self, move_request: MoveRequest) -> dict:
        """Convert a MoveRequest to a dictionary."""
        return {
            "turn": move_request.turn,
            "board": {
                "height": move_request.board.height,
                "width": move_request.board.width,
                "food": [{"x": p.x, "y": p.y} for p in move_request.board.food],
                "hazards": [{"x": p.x, "y": p.y} for p in move_request.board.hazards],
                "snakes": [
                    {
                        "id": s.id,
                        "body": [{"x": p.x, "y": p.y} for p in s.body],
                        "head": {"x": s.head.x, "y": s.head.y},
                    }
                    for s in move_request.board.snakes
                ],
            },
            "you": {
                "id": move_request.you.id,
                "body": [{"x": p.x, "y": p.y} for p in move_request.you.body],
                "head": {"x": move_request.you.head.x, "y": move_request.you.head.y},
            },
        }
