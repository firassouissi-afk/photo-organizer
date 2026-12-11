"""Sort photos into year/month folders by EXIF capture date."""

from __future__ import annotations

import argparse
import shutil
from datetime import datetime
from pathlib import Path

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".tif", ".tiff"}


def dated_destination(root: Path, source: Path, captured: datetime) -> Path:
    """Build a year/month destination with a collision-safe filename."""
    folder = root / f"{captured.year:04d}" / f"{captured.month:02d}"
    destination = folder / source.name
    counter = 1
    while destination.exists():
        destination = folder / f"{source.stem}_{counter}{source.suffix}"
        counter += 1
    return destination


def capture_date(path: Path) -> datetime | None:
    """Read the EXIF original timestamp, returning None when unavailable."""
    from PIL import Image

    with Image.open(path) as image:
        exif = image.getexif()
        raw = exif.get(36867) or exif.get(306)
    if not raw:
        return None
    try:
        return datetime.strptime(str(raw), "%Y:%m:%d %H:%M:%S")
    except ValueError:
        return None


def organize(folder: Path, execute: bool = False) -> list[tuple[Path, Path]]:
    """Plan photo moves and perform them only when requested."""
    if not folder.is_dir():
        raise ValueError(f"Not a directory: {folder}")
    plans = []
    for source in sorted(folder.iterdir()):
        if source.suffix.lower() not in IMAGE_SUFFIXES:
            continue
        captured = capture_date(source)
        if captured is None:
            print(f"Skipping (no EXIF date): {source.name}")
            continue
        destination = dated_destination(folder, source, captured)
        plans.append((source, destination))
        print(f"{source.name} -> {destination.relative_to(folder)}")
        if execute:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source), str(destination))
    return plans


def main() -> None:
    """Run the photo organizer CLI."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    try:
        organize(args.folder, args.execute)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
