"""Battlesnake engine data source implementation."""

import json
import requests
import websocket
from typing import List
from urllib.parse import urlparse

from .data_source import DataSource
from ..entities import MoveRequest
from ..mapper.game.engine_event_to_game_mapper import EngineEventToGameMapper
from ..entities.engine import EngineEvent, EngineGameResponse


class BattlesnakeEngineDataSource(DataSource):
    """Data source that fetches game data from Battlesnake engine."""

    def __init__(self, game_id: str, engine_uri: str = "https://engine.battlesnake.com"):
        """Initialize with game ID and engine URI."""
        self.game_id = game_id
        self.engine_uri = engine_uri
        self.mapper = EngineEventToGameMapper()

    def get_frames(self) -> List[MoveRequest]:
        """Fetch frames from the Battlesnake engine."""
        parsed = urlparse(self.engine_uri)
        scheme = parsed.scheme
        host = parsed.netloc or parsed.path

        # Get game info via REST API
        game_url = f"{scheme}://{host}/games/{self.game_id}"
        response = requests.get(game_url)
        response.raise_for_status()
        game_data = response.json()

        # Parse game response
        game_response = self._parse_game_response(game_data)

        # Connect to WebSocket for events
        ws_scheme = "wss" if scheme == "https" else "ws"
        ws_url = f"{ws_scheme}://{host}/games/{self.game_id}/events"

        frames = []
        event_buffer = []

        def on_message(ws, message):
            event_data = json.loads(message)
            if event_data.get("Type") == "frame":
                event = self._parse_event(event_data)
                event_buffer.append(event)

        def on_error(ws, error):
            pass

        def on_close(ws, close_status_code, close_msg):
            pass

        ws = websocket.WebSocketApp(
            ws_url, on_message=on_message, on_error=on_error, on_close=on_close
        )
        ws.run_forever()

        # Remove last incomplete frame if needed
        if event_buffer and len(event_buffer) > 0:
            event_buffer = event_buffer[:-1]

        # Convert events to game frames
        width = game_response.Game.Width
        height = game_response.Game.Height

        for event in event_buffer:
            frame = self.mapper.map_to_game(event.Data, width, height)
            frames.append(frame)

        return frames

    def _parse_game_response(self, data: dict) -> EngineGameResponse:
        """Parse EngineGameResponse from dictionary."""
        from ..entities.engine import (
            EngineGameInfo,
            EngineEventFrameData,
            EngineEventSnake,
            EngineEventPoint,
        )

        game = data["Game"]
        last_frame = data["LastFrame"]

        game_info = EngineGameInfo(
            ID=game["ID"], Width=game["Width"], Height=game["Height"]
        )

        frame_data = EngineEventFrameData(
            Turn=last_frame["Turn"],
            Snakes=[
                EngineEventSnake(
                    ID=s["ID"],
                    Body=[EngineEventPoint(X=p["X"], Y=p["Y"]) for p in s["Body"]],
                    Death=s.get("Death"),
                )
                for s in last_frame["Snakes"]
            ],
            Food=[EngineEventPoint(X=p["X"], Y=p["Y"]) for p in last_frame["Food"]],
            Hazards=[
                EngineEventPoint(X=p["X"], Y=p["Y"]) for p in last_frame["Hazards"]
            ],
        )

        return EngineGameResponse(Game=game_info, LastFrame=frame_data)

    def _parse_event(self, data: dict) -> EngineEvent:
        """Parse EngineEvent from dictionary."""
        from ..entities.engine import (
            EngineEventFrameData,
            EngineEventSnake,
            EngineEventPoint,
        )

        event_data = data["Data"]

        frame_data = EngineEventFrameData(
            Turn=event_data["Turn"],
            Snakes=[
                EngineEventSnake(
                    ID=s["ID"],
                    Body=[EngineEventPoint(X=p["X"], Y=p["Y"]) for p in s["Body"]],
                    Death=s.get("Death"),
                )
                for s in event_data["Snakes"]
            ],
            Food=[EngineEventPoint(X=p["X"], Y=p["Y"]) for p in event_data["Food"]],
            Hazards=[
                EngineEventPoint(X=p["X"], Y=p["Y"]) for p in event_data["Hazards"]
            ],
        )

        return EngineEvent(Type=data["Type"], Data=frame_data)
