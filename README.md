<img width="631" height="233" alt="image" src="https://github.com/user-attachments/assets/1994ccd7-3180-4343-b28e-3c5db3121fae" />


A tiny cli tool for extracting sprites from tile sheets.

![cli_header](image.png)

## Features

- Extract sprites using custom tile dimensions.
- Automatically skip completely transparent tiles.
- Export individual sprites as PNG files.
- If your terminal supports drag-and-drop, you can drag and drop.

## TODO
- Image format validation (check if it is a png, jpeg and etc).
- User-defined output directory.
- Confirmation before overwriting existing sprite files.
- Batch processing of multiple sprite sheets.
- SCSS border boilerplate code if asked
- Maybe something for GODOT

## Requirements

- Python 3.13 or higher
- [uv](https://docs.astral.sh/uv/)

## Installation

```bash
git clone https://github.com/bea19962/sprite-extractor.git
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
