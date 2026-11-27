from sprite_extractor.cli import parse_args
from sprite_extractor.extractor import extract_sprites
from sprite_extractor.ui import (
    ask_image_path,
    ask_tile_height,
    ask_tile_width,
    console,
    show_error,
    show_intro,
    show_section,
    show_success,
)


def main() -> None:
    args = parse_args()

    show_intro()
    show_section("EXTRACTION SETTINGS")

    try:
        image_path = args.image_path

        if image_path is None:
            image_path = ask_image_path()

        image_path = image_path.expanduser()

        if not image_path.is_file():
            raise FileNotFoundError(image_path)

        tile_width = args.width
        tile_height = args.height

        if tile_width is None:
            tile_width = ask_tile_width()

        if tile_height is None:
            tile_height = ask_tile_height()

        show_section("EXTRACTING SPRITES")

        with console.status(
            "[primary]Processing image...[/primary]",
            spinner="dots",
        ):
            exported_sprites = extract_sprites(
                image_path,
                tile_width,
                tile_height,
            )

        for sprite in exported_sprites:
            show_success(sprite.name)

        show_section("EXTRACTION COMPLETE")

        show_success(f"Successfully exported {len(exported_sprites)} sprites!")

        output_directory = image_path.parent / f"{image_path.stem}_tiles"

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
