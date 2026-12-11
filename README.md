# Photo Organizer

Sorts photos into year/month folders using EXIF capture dates, with a preview-only default.

## Features

- Reads `DateTimeOriginal` EXIF metadata
- Organizes images into `YYYY/MM`
- Dry-run by default; `--execute` performs moves

## Tech stack

Python 3.10+ and Pillow.

## Installation

```console
python -m pip install -r requirements.txt
```

## Usage

```console
python main.py ./photos
python main.py ./photos --execute
```

The preview prints paths such as `2024/07/holiday.jpg`. Files lacking EXIF capture dates are left in place.

## How it works

Pillow reads the EXIF capture time. Images without a valid capture date are skipped rather than assigned a guessed date.

## Project structure

```text
11-photo-organizer/
├── main.py
└── tests/
    └── test_photo_organizer.py
```

## Running the tests

```console
python -m pytest
```

## Possible improvements

- Add duplicate detection by content hash
- Support timezone metadata and more camera formats

## License (MIT)

See [LICENSE](LICENSE).
