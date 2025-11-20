"""Engine API entities for Battlesnake engine communication."""

from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class EngineEventPoint:
    """A point in the engine API format."""

    X: int
    Y: int


@dataclass(frozen=True)
class EngineEventSnake:
    """A snake in the engine API format."""

    ID: str
    Body: List[EngineEventPoint]
    Death: Optional[dict] = None


@dataclass(frozen=True)
class EngineEventFrameData:
    """Frame data from the engine API."""

    Turn: int
    Snakes: List[EngineEventSnake]
    Food: List[EngineEventPoint]
    Hazards: List[EngineEventPoint]


@dataclass(frozen=True)
class EngineEvent:
    """An event from the engine WebSocket."""

    Type: str
    Data: EngineEventFrameData


@dataclass(frozen=True)
class EngineGameInfo:
    """Game information from the engine API."""

    ID: str
    Width: int
    Height: int


@dataclass(frozen=True)
class EngineGameResponse:
    """Response from the engine game API."""

    Game: EngineGameInfo
    LastFrame: EngineEventFrameData
