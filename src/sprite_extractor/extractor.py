from pathlib import Path

from PIL import Image


def extract_sprites(
    image_path: Path,
    tile_width: int,
    tile_height: int,
    output_directory: Path | None = None,
) -> list[Path]:
    """
    Divides the source image into equally sized tiles and exports
    them as individual PNG files. Completely transparent tiles
    are skipped.

    The exported sprites are saved in a directory alongside the
    source image, named after the original file with a "_tiles"
    suffix.

    NOTE: The image must be divisible.
    """
    if tile_width <= 0 or tile_height <= 0:
        raise ValueError("Tile dimensions must be positive.")

    with Image.open(image_path) as source:
        image = source.convert("RGBA")

    if image.width % tile_width or image.height % tile_height:
        raise ValueError("Image dimensions must be divisible by the tile size.")

    if output_directory is None:
        output_directory = image_path.parent / f"{image_path.stem}_tiles"

    output_directory = output_directory.expanduser()
    output_directory.mkdir(parents=True, exist_ok=True)

    columns = image.width // tile_width
    rows = image.height // tile_height

    exported_sprites: list[Path] = []

    for row in range(rows):
        for column in range(columns):
            x = column * tile_width
            y = row * tile_height

            tile = image.crop(
                (
                    x,
                    y,
                    x + tile_width,
                    y + tile_height,
                )
            )

            if tile.getchannel("A").getbbox() is None:
                continue

            output_path = output_directory / f"sprite_{row}_{column}.png"

            tile.save(output_path)
            exported_sprites.append(output_path)

    return exported_sprites
