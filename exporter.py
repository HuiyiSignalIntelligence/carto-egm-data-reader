"""Export parsed data to Excel."""

from pathlib import Path
from typing import Any


def export_to_excel(data: Any, output_path: Path) -> None:
    """Write ``data`` to ``output_path`` as an Excel workbook."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Placeholder: use pandas + openpyxl when data structures are defined.
    output_path.touch()
