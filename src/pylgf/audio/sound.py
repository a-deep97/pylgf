"""Sound description that can be attached to entities. No Pygame imports."""

from __future__ import annotations

from dataclasses import dataclass
from os import PathLike


@dataclass(frozen=True)
class Sound:
    """A sound file and the volume to play it at (0.0 to 1.0)."""

    path: str | PathLike[str]
    volume: float = 1.0
