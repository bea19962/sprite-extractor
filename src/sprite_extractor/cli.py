import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="sprite-extractor",
        description=" ⋆⭒˚.⋆ Extract individual sprites from a sprite sheet ⋆⭒˚.⋆",
        add_help=False,
    )

    parser.add_argument(
        "image_path",
        nargs="?",
        type=Path,
        help=" ⋆⭒˚.⋆ Path to the sprite sheet ⋆⭒˚.⋆",
    )

    parser.add_argument(
        "-w",
        "--width",
        type=int,
        help=" ⋆⭒˚.⋆ Tile width in pixels ⋆⭒˚.⋆",
    )

    parser.add_argument(
        "-H",
        "--height",
        type=int,
        help=" ⋆⭒˚.⋆ Tile height in pixels ⋆⭒˚.⋆",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help=" ⋆⭒˚.⋆ Output directory for extracted sprites ⋆⭒˚.⋆",
    )

    parser.add_argument(
        "-h",
        "--help",
        action="help",
        help=" ⋆⭒˚.⋆ Show this help message and exit ⋆⭒˚.⋆",
    )

    return parser.parse_args()
