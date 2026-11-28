# ⋆⭒˚.⋆ Sprite Extractor ⋆⭒˚.⋆

A tiny cli tool for extracting sprites from tile sheets.

![cli_header](image.png)

## ⋆⭒˚.⋆ Features ⋆⭒˚.⋆

- Extract sprites using custom tile dimensions.
- Skips completely transparent tiles.
- Export individual sprites as PNG files.
- If your terminal supports drag-and-drop, you can drag and drop.
- SCSS export


## ⋆⭒˚.⋆ Requirements ⋆⭒˚.⋆

- Python 3.13 or higher
- [uv](https://docs.astral.sh/uv/)

## ⋆⭒˚.⋆ Installation ⋆⭒˚.⋆

```bash
git clone https://github.com/bea19962/sprite-extractor.git
cd sprite-extractor
uv sync
```

## ⋆⭒˚.⋆ Usage ⋆⭒˚.⋆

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
└── ...
```

## ⋆⭒˚.⋆ Available arguments ⋆⭒˚.⋆

| Argument         | Description                            |
| ---------------- | -------------------------------------- |
| `image_path`     | Path to the sprite sheet               |
| `-w`, `--width`   | Tile width in pixels                   |
| `-H`, `--height`  | Tile height in pixels                  |
| `-o`, `--output`  | Custom output directory                |
| `-e`, `--export`  | Export sprites in ready-to-use formats |
| `-h`, `--help`    | Display available arguments            |

## ⋆⭒˚.⋆ Built with ⋆⭒˚.⋆

- **Python** — Core application
- **Pillow** — Image processing
- **Rich** — Terminal interface
- **Jinja2** — Template generation
- **uv** — Project and dependency management
- **Ruff** — Linting and formatting

---

## ⋆⭒˚.⋆ TODO ⋆⭒˚.⋆
- Confirmation before overwriting existing sprite files.
- Batch processing of multiple sprite sheets.
- SCSS border boilerplate code if asked
- Maybe something for GODOT

Made by **⋆⭒˚.⋆ BananaGrill ⋆⭒˚.⋆** 