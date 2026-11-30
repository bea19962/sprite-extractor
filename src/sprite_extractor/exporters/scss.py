from pathlib import Path

from sprite_extractor.templates.renderer import render_template


def export_scss(
    sprites: list[Path],
    tile_width: int,
    tile_height: int,
    output_directory: Path,
) -> Path:
    """Export sprites as a ready-to-use SCSS stylesheet."""
    return render_template(
        template_name="sprites.scss.j2",
        output_path=output_directory / "sprites.scss",
        sprites=sprites,
        tile_width=tile_width,
        tile_height=tile_height,
    )
