# ⋆⭒˚.⋆ Sprite Extractor ⋆⭒˚.⋆

A lightweight Python CLI tool for extracting individual sprites from sprite sheets. Designed for pixel artists and game developers, featuring a retro-inspired terminal interface with an animated ASCII starfield.

## Features

- Extract sprites using custom tile dimensions.
- Automatically skip completely transparent tiles.
- Export individual sprites as PNG files.
- Interactive prompts and terminal drag-and-drop support.
- Animated ASCII introduction with a lavender color theme.

## TODO
- Image format validation (check if it is a png, jpeg and etc).
- User-defined output directory.
- Confirmation before overwriting existing sprite files.
- Batch processing of multiple sprite sheets.

## Requirements

- Python 3.13 or higher
- [uv](https://docs.astral.sh/uv/)

## Installation

```bash
git clone <repository-url>
cd sprite-extractor
uv sync
```

## Usage

Start the interactive CLI:

```bash
uv run sprite-extractor
```

Alternatively, provide the image path and tile dimensions directly:

```bash
uv run sprite-extractor sprites.png -w 32 -H 32
```

The image dimensions must be divisible by the specified tile dimensions.

Extracted sprites are saved in a directory alongside the original image:

```text
sprites_tiles/
├── sprite_0_0.png
├── sprite_0_1.png
└── sprite_1_0.png
```

## Built with

- **Python** — Core application
- **Pillow** — Image processing
- **Rich** — Terminal interface
- **uv** — Project and dependency management
- **Ruff** — Linting and formatting

---

Made by **⋆⭒˚.⋆ BananaGrill ⋆⭒˚.⋆** 