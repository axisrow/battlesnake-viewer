"""Factory for creating data sources."""

from pathlib import Path
from urllib.parse import urlparse

from .data_source import DataSource
from .json_file_datasource import JsonFileDataSource
from .battlesnake_engine_datasource import BattlesnakeEngineDataSource
from .local_json_files_cache_provider import LocalJsonFilesCacheProvider


class DataSourceFactory:
    """Factory for creating appropriate data sources."""

    @staticmethod
    def create(uri_or_file: str) -> DataSource:
        """Create a data source based on the input URI or file path."""
        # Handle battlesnake:// scheme
        if uri_or_file.startswith("battlesnake://"):
            game_id = uri_or_file.replace("battlesnake://", "")
            engine = BattlesnakeEngineDataSource(
                game_id, "https://engine.battlesnake.com"
            )
            return LocalJsonFilesCacheProvider(
                engine, game_id, "https://engine.battlesnake.com"
            )

        # Handle https://play.battlesnake.com URLs
        if uri_or_file.startswith("https://play.battlesnake.com"):
            parsed = urlparse(uri_or_file)
            path_parts = parsed.path.strip("/").split("/")
            if len(path_parts) >= 2 and path_parts[0] == "game":
                game_id = path_parts[1]
                engine = BattlesnakeEngineDataSource(
                    game_id, "https://engine.battlesnake.com"
                )
                return LocalJsonFilesCacheProvider(
                    engine, game_id, "https://engine.battlesnake.com"
                )

        # Handle custom engine URLs
        if uri_or_file.startswith("http://") or uri_or_file.startswith("https://"):
            parsed = urlparse(uri_or_file)
            path_parts = parsed.path.strip("/").split("/")
            if len(path_parts) >= 2 and path_parts[0] == "game":
                game_id = path_parts[1]
                engine_uri = f"{parsed.scheme}://{parsed.netloc}"
                engine = BattlesnakeEngineDataSource(game_id, engine_uri)
                return LocalJsonFilesCacheProvider(engine, game_id, engine_uri)

        # Handle file:// scheme
        if uri_or_file.startswith("file://"):
            file_path = uri_or_file.replace("file://", "")
            return JsonFileDataSource(file_path)

        # Handle local file path
        if Path(uri_or_file).exists():
            return JsonFileDataSource(uri_or_file)

        raise ValueError(f"Unable to determine data source for: {uri_or_file}")
