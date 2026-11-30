"""Modèle de timeline non destructive.

La timeline ne contient que des références aux fichiers sources (chemin + timecodes)
et des instructions d'effets. Les sources ne sont jamais modifiées.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path


@dataclass
class Clip:
    source: str            # chemin du fichier source (lecture seule)
    start: float           # secondes, dans la source
    end: float             # secondes, dans la source
    speed: float = 1.0     # 1.0 = vitesse normale
    zoom: float = 1.0      # 1.0 = pas de zoom, 1.15 = punch-in léger
    caption: str | None = None

    @property
    def duration(self) -> float:
        return (self.end - self.start) / self.speed


@dataclass
class Timeline:
    clips: list[Clip] = field(default_factory=list)
    width: int = 1920
    height: int = 1080
    fps: float = 30.0

    @property
    def duration(self) -> float:
        return sum(c.duration for c in self.clips)

    def to_json(self, path: str | Path) -> None:
        Path(path).write_text(json.dumps(asdict(self), indent=2, ensure_ascii=False))

    @classmethod
    def from_json(cls, path: str | Path) -> "Timeline":
        data = json.loads(Path(path).read_text())
        clips = [Clip(**c) for c in data.pop("clips", [])]
        return cls(clips=clips, **data)
