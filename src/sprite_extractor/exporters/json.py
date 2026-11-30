import json
from pathlib import Path

from sprite_extractor.utility.image import Sprite


def export_json(
    sprites: list[Sprite],
    output_directory: Path,
) -> Path:
    """Export sprites as a ready-to-use JSON asset definition."""
    data = {
        "sprites": {
            sprite.path.stem: {
                "src": sprite.path.name,
                "width": sprite.width,
                "height": sprite.height,
            }
            for sprite in sprites
        }
    }

    output_path = output_directory / "sprites.json"

    output_path.write_text(
        json.dumps(data, indent=4),
        encoding="utf-8",
    )

    return output_path
