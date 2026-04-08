"""Parse Carto text exports (ECG / electrode positions)."""

from pathlib import Path
from typing import Any


def parse_ecg_export(path: Path) -> Any:
    """Parse a ``*_ECG_Export.txt`` file. Returns a placeholder until implemented."""
    _ = path.read_text(encoding="utf-8", errors="replace")
    return None


def parse_electrode_positions(path: Path) -> Any:
    """Parse a ``*_MAGNETIC_20_POLE_*_Eleclectrode_Positions.txt`` file."""
    _ = path.read_text(encoding="utf-8", errors="replace")
    return None
