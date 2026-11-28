import random
import time
from pathlib import Path
from typing import Final

from rich.console import Console
from rich.live import Live
from rich.prompt import IntPrompt, Prompt
from rich.text import Text
from rich.theme import Theme
from sprite_extractor.utillity.path import normalize_path

WIDTH: Final[int] = 60
HEIGHT: Final[int] = 12
INTRO_DURATION: Final[float] = 2.5
STARS: Final[int] = 40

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

# https://asciiforge.com/en/text-to-ascii/
# logo cant be larger than the width and height in render_starfield()
LOGO = r"""
  ___ ___ ___ ___ _____ ___
 / __| _ \ _ \_ _|_   _| __|
 \__ \  _/   /| |  | | | _|
 |___/_| |_|_\___| |_| |___|

      E X T R A C T O R
"""


def render_starfield(
    stars: list[tuple[int, int, int]],
    frame: int,
    width: int = WIDTH,
    height: int = HEIGHT,
) -> Text:
    """
    Render a frame of the animated starfield with a centered ASCII logo.

    Stars remain at fixed positions while their characters change
    according to the current frame and their animation phase.

    """
    grid = [[" " for _ in range(width)] for _ in range(height)]

    characters = [" ", ".", "+", "*"]

    for x, y, phase in stars:
        index = (frame // 3 + phase) % len(characters)
        grid[y][x] = characters[index]

    logo_lines = LOGO.strip("\n").splitlines()

    start_y = (height - len(logo_lines)) // 2

    for index, line in enumerate(logo_lines):
        start_x = (width - len(line)) // 2

        for offset, character in enumerate(line):
            grid[start_y + index][start_x + offset] = character

    return Text(
        "\n".join("".join(row) for row in grid),
        style="primary",
    )


def show_intro(duration: float = INTRO_DURATION) -> None:
    """
    Display an animated starfield with a centered ASCII logo.

    Randomly generates star positions and animation phases.
    Falls back to a static title if the terminal is too narrow
    or does not support interactive output.

    """
    width = min(WIDTH, console.width)
    height = HEIGHT

    if not console.is_terminal or width < 30:
        console.print("SPRITE EXTRACTOR", style="primary")
        return

    # sets random coordinaties for 40 stars
    stars = [
        (
            random.randrange(width),
            random.randrange(height),
            random.randrange(12),
        )
        for _ in range(STARS)
    ]

    # Starts the live terminal animation.
    with Live(
        console=console,
        refresh_per_second=12,
    ) as live:
        start = time.monotonic()
        frame = 0

        while time.monotonic() - start < duration:
            live.update(
                render_starfield(
                    stars,
                    frame,
                    width,
                    height,
                )
            )

            frame += 1
            time.sleep(1 / 12)

    console.print(
        "V.0.1.0 // BANANAGRILL",
        style="secondary",
        justify="center",
    )

    console.rule(style="secondary")


def ask_image_path() -> Path:
    """
    Asks the user to add a path of the image.
    Drag and drop is also possible if the terminal supports it.

    At the moment just check if the image exists and not if it
    has a valid format.

    """
    console.print(
        "Drag and drop your sprite sheet here or enter its path.",
        style="secondary",
    )

    while True:
        raw_path = Prompt.ask(
            "[primary]›[/primary] Image path",
            console=console,
        )

        image_path = Path(raw_path.strip().strip("\"'")).expanduser()

        if image_path.is_file():
            return image_path

        show_error("File not found. Please try again.")


def ask_tile_width() -> int:
    return IntPrompt.ask(
        "[primary]›[/primary] Tile width",
        console=console,
    )


def ask_tile_height() -> int:
    return IntPrompt.ask(
        "[primary]›[/primary] Tile height",
        console=console,
    )


def ask_output(default: Path) -> Path:
    """Ask the user to specify an output directory."""
    console.print(
        "Enter an output folder or press Enter to use the default.",
        style="secondary",
    )

    while True:
        raw_path = Prompt.ask(
            "[primary]›[/primary] Output folder",
            default=str(default),
            console=console,
        )

        output_directory = normalize_path(raw_path)

        if output_directory.exists() and not output_directory.is_dir():
            show_error("The specified path is not a directory.")
            continue

        return output_directory

def show_success(message: str) -> None:
    console.print(
        f"✓ {message}",
        style="success",
        markup=False,
    )


def show_error(message: str) -> None:
    console.print(
        f"X {message}",
        style="error",
        markup=False,
    )


def show_section(title: str) -> None:
    console.print()
    console.rule(title, style="primary")
