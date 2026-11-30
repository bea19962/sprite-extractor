from pathlib import Path

from rich.prompt import IntPrompt, Prompt
from rich.table import Table
from rich.prompt import Confirm

from sprite_extractor.templates.theme import console
from sprite_extractor.utility.image import InputImage, validate_format
from sprite_extractor.utility.path import normalize_path
from sprite_extractor.exporters import get_available_exporters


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
        image_path = normalize_path(raw_path)

        if not image_path.is_file():
            show_error("File not found. Please try again.")
            continue

        if not validate_format(image_path):
            show_error("Unsupported image format. Please try again.")
            continue

        return image_path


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


def ask_format() -> list[str]:
    """Prompt the user to select additional export formats."""
    available_formats = get_available_exporters()

    console.print(
        f"Available formats: {', '.join(available_formats)}",
        style="secondary",
    )
    console.print(
        "Separate formats with a comma or press Enter to skip.",
        style="secondary",
    )

    while True:
        raw_formats = Prompt.ask(
            "[primary]›[/primary] Export formats",
            default="",
            show_default=False,
            console=console,
        )

        formats = [
            value.strip().lower() for value in raw_formats.split(",") if value.strip()
        ]

        if all(value in available_formats for value in formats):
            return list(dict.fromkeys(formats))

        show_error("Unsupported export format. Please try again.")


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


def ask_overwrite(output_directory: Path) -> bool:
    """Ask the user whether to overwrite existing files."""
    console.print(
        f"Output directory already exists: {output_directory}",
        style="secondary",
    )

    return Confirm.ask(
        "[primary]›[/primary] Overwrite existing files?",
        default=False,
        console=console,
    )


def ask_continue() -> bool:
    """Ask the user whether to extract another sprite sheet."""
    return Confirm.ask(
        "[primary]›[/primary] Extract another sprite sheet?",
        default=False,
        console=console,
    )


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


def show_image_metadata(image: InputImage) -> None:
    """Display the metadata of the input image."""
    show_section("IMAGE METADATA")

    table = Table(
        show_header=False,
        box=None,
        padding=(0, 2),
    )

    table.add_column(style="secondary")
    table.add_column(style="primary")

    table.add_row("Filename", image.path.name)
    table.add_row("Width", f"{image.width} px")
    table.add_row("Height", f"{image.height} px")
    table.add_row("Format", image.format or "Unknown")
    table.add_row("Color mode", image.mode)
    table.add_row("File size", f"{image.file_size / 1024:.2f} KiB")

    console.print(table)
