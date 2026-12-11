"""Tests for EXIF-based destination planning."""

from datetime import datetime
from pathlib import Path

from main import dated_destination


def test_destination_uses_year_and_month(tmp_path):
    """Capture date determines the organized destination."""
    assert dated_destination(
        tmp_path, Path("holiday.jpg"), datetime(2024, 7, 9, 10, 30)
    ) == tmp_path / "2024" / "07" / "holiday.jpg"


def test_existing_destination_gets_unique_suffix(tmp_path):
    """An existing photo name is not overwritten."""
    destination = tmp_path / "2024" / "07" / "holiday.jpg"
    destination.parent.mkdir(parents=True)
    destination.write_text("existing", encoding="utf-8")
    assert dated_destination(
        tmp_path, Path("holiday.jpg"), datetime(2024, 7, 9)
    ).name == "holiday_1.jpg"
