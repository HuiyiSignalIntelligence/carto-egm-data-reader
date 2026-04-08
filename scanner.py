"""Locate Carto export files under a patient or study folder."""

from pathlib import Path
from typing import List


def find_export_files(root: Path) -> List[Path]:
    """Return paths to recognized Carto export files under ``root``."""
    if not root.is_dir():
        return []
    # Placeholder: extend with glob patterns for ECG export and electrode positions.
    return sorted(root.rglob("*.txt"))
