"""Local JSON files cache provider implementation."""

from pathlib import Path
from typing import List
from urllib.parse import urlparse

from .data_source import CacheProvider, DataSource
from .json_file_datasource import JsonFileDataSource
from ..entities import MoveRequest


class LocalJsonFilesCacheProvider(CacheProvider):
    """Cache provider that stores game data in local JSON files."""

    def __init__(self, wrapped_source: DataSource, game_id: str, engine_uri: str):
        """Initialize with a data source to wrap."""
        self.wrapped_source = wrapped_source
        self.game_id = game_id
        self.engine_uri = engine_uri
        self.cache_file = self._get_cache_file_path()

    def _get_cache_file_path(self) -> Path:
        """Get the cache file path."""
        parsed = urlparse(self.engine_uri)
        hostname = parsed.netloc or parsed.path or "default"

        cache_dir = Path.home() / ".battlesnake-viewer" / hostname
        cache_dir.mkdir(parents=True, exist_ok=True)

        return cache_dir / f"{self.game_id}.json"

    def get_frames(self) -> List[MoveRequest]:
        """Get frames, using cache if available."""
        if self.cache_file.exists():
            return self.load_from_cache()
        else:
            frames = self.wrapped_source.get_frames()
            self.save_to_cache(frames)
            return frames

    def load_from_cache(self) -> List[MoveRequest]:
        """Load frames from cache file."""
        cache_source = JsonFileDataSource(str(self.cache_file))
        return cache_source.load_from_cache()

    def save_to_cache(self, frames: List[MoveRequest]) -> None:
        """Save frames to cache file."""
        cache_source = JsonFileDataSource(str(self.cache_file))
        cache_source.save_to_cache(frames)
