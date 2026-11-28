from pathlib import Path


def normalize_path(raw_path: str) -> Path:
    """Normalize manually entered and drag-and-drop paths."""
    cleaned_path = raw_path.strip()

    cleaned_path = cleaned_path.removeprefix("& ").strip()
    cleaned_path = cleaned_path.strip("\"'")

    return Path(cleaned_path).expanduser()
