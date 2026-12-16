"""Runtime folders, and the one function that turns client input into a path."""
import os
from pathlib import Path

BASE_DIR = Path(os.getenv("LOCALAPPDATA", Path.home())) / "PaintDefectAnalyzer"
UPLOADS_DIR = BASE_DIR / "uploads"
RESULTS_DIR = BASE_DIR / "results"
DOWNLOADS_DIR = BASE_DIR / "downloads"
TEMP_DIR = BASE_DIR / "temp"
MODELS_DIR = Path(__file__).parent / "models"

for _d in (UPLOADS_DIR, RESULTS_DIR, DOWNLOADS_DIR, TEMP_DIR):
    _d.mkdir(parents=True, exist_ok=True)


class UnsafePathError(ValueError):
    """The requested path is not strictly inside its folder."""


def safe_path(base: Path, *parts: str) -> Path:
    """Join parts onto base, refusing anything that is base itself or outside it."""
    root = base.resolve()
    target = root.joinpath(*parts).resolve()
    if target == root or not target.is_relative_to(root):
        raise UnsafePathError("Invalid path")
    return target
