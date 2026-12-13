import os

os.environ["HDF5_USE_FILE_LOCKING"] = "FALSE"

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _version


def _source_tree_version() -> str | None:
    """The version in pyproject.toml when pyclm runs from a source checkout.

    An editable install keeps the version it was installed with in its
    metadata until it is reinstalled, so a clone that was pulled forward
    would otherwise report an old version.
    """
    import re
    from pathlib import Path

    pyproject = Path(__file__).resolve().parents[2] / "pyproject.toml"
    try:
        text = pyproject.read_text(encoding="utf-8")
    except OSError:
        return None
    if not re.search(r'^name\s*=\s*"closed-loop-microscopy"', text, re.MULTILINE):
        return None
    match = re.search(r'^version\s*=\s*"([^"]+)"', text, re.MULTILINE)
    return match.group(1) if match else None


try:
    # the distribution is closed-loop-microscopy; the import name is pyclm
    __version__ = _version("closed-loop-microscopy")
except PackageNotFoundError:  # a source tree that was never installed
    __version__ = "unknown"
__version__ = _source_tree_version() or __version__

from .controller import Controller
from .core import (
    AcquisitionPlan,
    MicroscopePosition,
    PatternContext,
    PatternMethod,
    SegmentationMethod,
    TrackingMethod,
    Tracks,
)
from .core.measure import PerTrack, Regions, nuclear_cytosolic_ratio
from .core.position_mover import BasicPositionMover, PFSPositionMover, PositionMover
from .run_pyclm import run_pyclm
