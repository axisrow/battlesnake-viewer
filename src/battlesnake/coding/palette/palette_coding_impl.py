"""Implementation of palette coding with ANSI colors."""

from colorama import Fore, Back, Style

from .palette_coding import PaletteCoding


class PaletteCodingImpl(PaletteCoding):
    """Applies ANSI colors to characters."""

    SNAKE_COLORS = [
        Fore.CYAN,
        Fore.GREEN,
        Fore.RED,
        Fore.YELLOW,
    ]

    def get_empty(self, char: str) -> str:
        """Get the colored character for an empty cell."""
        return Fore.WHITE + char + Style.RESET_ALL

    def get_food(self, char: str) -> str:
        """Get the colored character for food."""
        return Fore.MAGENTA + Style.BRIGHT + char + Style.RESET_ALL

    def get_hazard(self, char: str) -> str:
        """Get the colored character for a hazard."""
        return Fore.WHITE + char + Style.RESET_ALL

    def get_snake(self, char: str, snake_index: int) -> str:
        """Get the colored character for a snake."""
        color = self.SNAKE_COLORS[snake_index % len(self.SNAKE_COLORS)]
        return color + char + Style.RESET_ALL
