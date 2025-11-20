"""Console viewer CLI application."""

import sys
import click
from colorama import init as colorama_init

from .datasource import DataSourceFactory
from .coding.snake import SnakeCodingFactory
from .coding.palette import PaletteCodingImpl
from .mapper.asciimatrix import (
    GameToBasicAsciiMatrixMapper,
    GameToColorfulAsciiMatrixMapper,
)
from .presentation import ConsoleGamePresentation


@click.command()
@click.argument("uri_or_file")
@click.option(
    "-f",
    "--format",
    "format_name",
    default="ascii",
    type=click.Choice(["ascii", "snek"], case_sensitive=False),
    help="Format for displaying the state. Possible values: ascii, snek. Default: ascii",
)
@click.option(
    "-t",
    "--turn",
    type=int,
    default=None,
    help="Display specific turn. Defaults to the last turn",
)
@click.option(
    "--color/--no-color",
    default=True,
    help="Enable colors. Default: true",
)
def main(uri_or_file: str, format_name: str, turn: int, color: bool):
    """Display Battlesnake game state.

    URI_OR_FILE: Uri of the Battlesnake engine game or JSON file.
    The JSON file should be in move request format. Examples:

      https://play.battlesnake.com/game/d3537a9c-8f1d-41f3-9596-0f4a38e00e29

      battlesnake://d3537a9c-8f1d-41f3-9596-0f4a38e00e29

      path/to/local-file.json
    """
    # Initialize colorama for cross-platform ANSI color support
    colorama_init()

    try:
        # Create data source
        data_source = DataSourceFactory.create(uri_or_file)

        # Get frames
        frames = data_source.get_frames()

        if not frames:
            click.echo("No frames found", err=True)
            sys.exit(1)

        # Select frame
        if turn is None:
            frame = frames[-1]
        else:
            matching_frames = [f for f in frames if f.turn == turn]
            if not matching_frames:
                click.echo(f"Turn {turn} not found", err=True)
                sys.exit(1)
            frame = matching_frames[0]

        # Create coding
        coding = SnakeCodingFactory.create(format_name)

        # Create mapper
        if color:
            palette = PaletteCodingImpl()
            mapper = GameToColorfulAsciiMatrixMapper(coding, palette)
        else:
            mapper = GameToBasicAsciiMatrixMapper(coding)

        # Create presentation
        presentation = ConsoleGamePresentation(mapper)

        # Execute
        presentation.execute(frame)

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
