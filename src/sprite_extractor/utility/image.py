from dataclasses import dataclass
from pathlib import Path
from typing import Final

from PIL import Image

SUPPORTED_FORMATS: Final[frozenset[str]] = frozenset(
    {
        "PNG",
        "JPG",
        "JPEG",
        "WEBP",
        "BMP",
        "TIF",
        "TIFF",
    }
)


@dataclass
class InputImage:
    path: Path
    width: int
    height: int
    format: str | None
    mode: str
    file_size: int


def get_image_metadata(image_path: Path) -> InputImage:
    """Collect metadata from the input image."""
    with Image.open(image_path) as image:
        return InputImage(
            path=image_path,
            width=image.width,
            height=image.height,
            format=image.format,
            mode=image.mode,
            file_size=image_path.stat().st_size,
        )


def validate_format(image_path: Path) -> bool:
    """Check whether the image has a supported file extension."""
    extension = image_path.suffix.lstrip(".").upper()
    return extension in SUPPORTED_FORMATS
