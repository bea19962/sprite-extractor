import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="sprite-extractor",
        description="Extract individual sprites from a sprite sheet.",
    )

    parser.add_argument(
        "image_path",
        nargs="?",
        type=Path,
        help="Path to the sprite sheet.",
    )

    parser.add_argument(
        "-w",
        "--width",
        type=int,
        help="Tile width in pixels.",
    )

    parser.add_argument(
        "-H",
        "--height",
        type=int,
        help="Tile height in pixels.",
    )

    return parser.parse_args()
