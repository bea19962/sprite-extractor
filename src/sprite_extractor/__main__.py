from sprite_extractor.cli import parse_args
from sprite_extractor.extractor import extract_sprites
from sprite_extractor.templates.banner import show_intro
from sprite_extractor.templates.theme import console
from sprite_extractor.ui import (
    ask_image_path,
    ask_output,
    ask_overwrite,
    ask_continue,
    ask_format,
    ask_tile_height,
    ask_tile_width,
    show_error,
    show_image_metadata,
    show_section,
    show_success,
)
from sprite_extractor.utility.image import get_image_metadata
from sprite_extractor.exporters.scss import export_scss
import sys
import argparse


def main() -> None:
    """Run the Sprite Extractor application."""
    args = parse_args()
    interactive = len(sys.argv) == 1

    show_intro()

    while True:
        run_extraction(args)

        if not interactive or not ask_continue():
            break

    if interactive:
        console.print(
            "Thank you for using Sprite Extractor!",
            style="secondary",
        )


if __name__ == "__main__":
    main()


def run_extraction(args: argparse.Namespace) -> None:

    show_section("EXTRACTION SETTINGS")

    try:
        # Recieve image
        image_path = args.image_path

        if image_path is None:
            image_path = ask_image_path()

        image_path = image_path.expanduser()

        if not image_path.is_file():
            raise FileNotFoundError(image_path)

        # Collect and display image metadata
        image_metadata = get_image_metadata(image_path)
        show_image_metadata(image_metadata)

        tile_width = args.width
        tile_height = args.height

        # Widht and Height validation
        if tile_width is None:
            tile_width = ask_tile_width()

        if tile_height is None:
            tile_height = ask_tile_height()

        # Export formats
        export_formats = args.export

        if export_formats is None:
            export_formats = ask_format()

        # Determine the output directory
        output_directory = args.output

        if output_directory is None:
            default_directory = image_path.parent / f"{image_path.stem}_tiles"
            output_directory = ask_output(default_directory)

        output_directory = output_directory.expanduser()

        # override folder
        if output_directory.is_dir() and any(output_directory.iterdir()):
            if not args.overwrite and not ask_overwrite(output_directory):
                console.print("Extraction cancelled.", style="secondary")
                return

        show_section("EXTRACTING SPRITES")

        with console.status(
            "[primary]Processing image...[/primary]",
            spinner="dots",
        ):
            exported_sprites = extract_sprites(
                image_path,
                tile_width,
                tile_height,
                output_directory=output_directory,
            )

            for sprite in exported_sprites:
                show_success(sprite.name)

            if "scss" in export_formats:
                scss_path = export_scss(
                    sprites=exported_sprites,
                    tile_width=tile_width,
                    tile_height=tile_height,
                    output_directory=output_directory,
                )

                show_success(scss_path.name)

        show_section("EXTRACTION COMPLETE")

        show_success(f"Successfully exported {len(exported_sprites)} sprites!")

        console.print(
            f"Output directory: {output_directory}",
            style="secondary",
            markup=False,
        )

    except (OSError, ValueError) as error:
        show_error(str(error))
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
