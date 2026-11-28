from pathlib import Path

from rich.prompt import IntPrompt, Prompt

from sprite_extractor.templates.theme import console
from sprite_extractor.utility.path import normalize_path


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
