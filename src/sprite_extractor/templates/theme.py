"""Visual theme configuration for Sprite Extractor."""

from rich.console import Console
from rich.theme import Theme

THEME = Theme(
    {
        "primary": "#c5afea",
        "secondary": "#8f7da8",
        "accent": "#e1caff",
        "success": "#a7d7b4",
        "error": "#e88b9c",
    }
)

console = Console(theme=THEME)
