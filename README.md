# ⋆⭒˚.⋆ Sprite Extractor ⋆⭒˚.⋆

A tiny CLI tool for extracting sprites from sprite sheets and exporting them in ready-to-use formats.

![cli_header](image.png)

## ⋆⭒˚.⋆ Features ⋆⭒˚.⋆

- Extract sprites using custom tile dimensions.
- Skip completely transparent tiles.
- Export individual sprites as PNG files.
- Drag and drop image files into supported terminals.

## ⋆⭒˚.⋆ Download ⋆⭒˚.⋆

Download the standalone executable for your operating system from the [GitHub Releases](https://github.com/bea19962/sprite-extractor/releases) page.

| Operating system | Executable |
| --- | --- |
| Windows (x64) | `sprite-extractor-windows-x64.exe` |
| Linux (x64) | `sprite-extractor-linux-x64` |
| macOS (Apple Silicon) | `sprite-extractor-macos-arm64` |
| macOS (Intel) | `sprite-extractor-macos-x64` |

No Python or uv installation is required when using the standalone executable.

### Windows

Double-click the downloaded executable to start the interactive CLI.

Since the executable is currently unsigned, Windows SmartScreen may display a security warning. Only proceed if you trust the downloaded file.

### Linux

Make the downloaded executable executable:

```bash
chmod +x sprite-extractor-linux-x64
./sprite-extractor-linux-x64
```

## ⋆⭒˚.⋆ Installation from source ⋆⭒˚.⋆

### Requirements

- Python 3.13 or higher
- [uv](https://docs.astral.sh/uv/)
- Git

```bash
git clone https://github.com/bea19962/sprite-extractor.git
cd sprite-extractor
uv sync
```

## ⋆⭒˚.⋆ Usage ⋆⭒˚.⋆

### Interactive mode

Start the interactive CLI:

```bash
uv run sprite-extractor
```

The application guides you through the extraction process:

1. Select the sprite sheet.
2. Enter the tile width and height.
3. Select additional export formats.
4. Choose the output directory.
5. Extract the sprites.
6. Choose whether to extract another sprite sheet.

### Command-line mode

Alternatively, provide the image path and tile dimensions directly:

```bash
uv run sprite-extractor sprites.png -w 32 -H 32
```

Specify a custom output directory:

```bash
uv run sprite-extractor sprites.png -w 32 -H 32 -o assets/sprites
```

Extract sprites with SCSS boilerplate:

```bash
uv run sprite-extractor sprites.png -w 32 -H 32 -e scss
```

The same arguments can be used with the standalone executable.

The image dimensions must be divisible by the specified tile dimensions.

### Output

By default, extracted sprites are saved in a directory alongside the original image:

```text
sprites_tiles/
├── sprite_0_0.png
├── sprite_0_1.png
├── sprite_1_0.png
└── ...
```

Completely transparent tiles are automatically skipped.

## ⋆⭒˚.⋆ Supported image formats ⋆⭒˚.⋆

- PNG
- JPG / JPEG
- WEBP
- BMP
- TIF / TIFF

All extracted sprites are exported as PNG files.

## ⋆⭒˚.⋆ Export formats ⋆⭒˚.⋆

### SCSS

The SCSS exporter generates a stylesheet containing sprite mappings, reusable mixins and CSS classes for the extracted sprites.

```text
sprites_tiles/
├── sprite_0_0.png
├── sprite_0_1.png
├── sprite_1_0.png
└── sprites.scss
```

This allows extracted sprites to be integrated directly into web projects.

## ⋆⭒˚.⋆ Available arguments ⋆⭒˚.⋆

| Argument | Description |
| --- | --- |
| `image_path` | Path to the sprite sheet |
| `-w`, `--width` | Tile width in pixels |
| `-H`, `--height` | Tile height in pixels |
| `-o`, `--output` | Custom output directory |
| `-e`, `--export` | Export sprites in ready-to-use formats |
| `--overwrite` | Skip the overwrite confirmation |
| `-h`, `--help` | Display available arguments |

## ⋆⭒˚.⋆ Building from source ⋆⭒˚.⋆

Standalone executables are built using PyInstaller.

```bash
uv sync
uv run pyinstaller --onefile --name sprite-extractor --collect-all sprite_extractor src/sprite_extractor/__main__.py
```

The generated executable can be found in the `dist/` directory.

For Windows builds with a custom application icon, use the additional `--icon` argument with the path to the ICO file.

GitHub Actions is used to automate platform-specific builds and release publishing.

## ⋆⭒˚.⋆ Built with ⋆⭒˚.⋆

- **Python** — Core application
- **Pillow** — Image processing
- **Rich** — Terminal interface
- **Jinja2** — Template generation
- **uv** — Project and dependency management
- **Ruff** — Linting and formatting
- **PyInstaller** — Standalone executables
- **GitHub Actions** — Automated builds and releases

---

## ⋆⭒˚.⋆ Roadmap ⋆⭒˚.⋆

### Core features

- [x] Sprite extraction
- [x] Transparent tile detection
- [x] Interactive CLI
- [x] SCSS export
- [x] Overwrite confirmation
- [x] Repeated interactive extraction
- [x] Custom application icon for Windows builds
- [ ] Batch processing of multiple sprite sheets
- [ ] Sprite extraction presets
- [ ] Automated tests

### Web development

- [ ] SCSS pixel-art border boilerplate
- [ ] CSS export
- [ ] JSON sprite metadata

### Godot

- [ ] TileSet resource generation (`.tres`)
- [ ] TileMap metadata
- [ ] Collision shape generation from collision maps


---

Made by **⋆⭒˚.⋆ BananaGrill ⋆⭒˚.⋆**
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