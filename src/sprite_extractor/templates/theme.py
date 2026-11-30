"""Visual theme configuration for Sprite Extractor."""

import shutil
from typing import Final

from rich.console import Console
from rich.theme import Theme

MAX_WIDTH: Final[int] = 60

THEME = Theme(
    {
        "primary": "#c5afea",
        "secondary": "#8f7da8",
        "accent": "#e1caff",
        "success": "#a7d7b4",
        "error": "#e88b9c",
    }
)

terminal_width = shutil.get_terminal_size().columns

console = Console(
    theme=THEME,
    width=min(MAX_WIDTH, terminal_width),
)
