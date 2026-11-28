import random
import time
from typing import Final

from rich.live import Live
from rich.text import Text

from sprite_extractor.templates.theme import console


WIDTH: Final[int] = 60
HEIGHT: Final[int] = 12
INTRO_DURATION: Final[float] = 2.5
STARS: Final[int] = 40
FPS: Final[int] = 12

# https://asciiforge.com/en/text-to-ascii/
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
    """Render a frame of the animated starfield."""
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


def show_intro(
    duration: float = INTRO_DURATION,
) -> None:
    """Display an animated starfield with a centered ASCII logo."""
    width = min(WIDTH, console.width)
    height = HEIGHT

    if not console.is_terminal or width < 30:
        console.print("SPRITE EXTRACTOR", style="primary")
        return

    stars = [
        (
            random.randrange(width),
            random.randrange(height),
            random.randrange(12),
        )
        for _ in range(STARS)
    ]

    with Live(
        console=console,
        refresh_per_second=FPS,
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
            time.sleep(1 / FPS)

    console.print(
        "V.0.1.0 // BANANAGRILL",
        style="secondary",
        justify="center",
        width=width,
    )

    console.print("─" * width, style="secondary")
