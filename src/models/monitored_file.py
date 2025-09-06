from dataclasses import dataclass
from pathlib import Path

@dataclass
class MonitoredFile:
    path: Path
    size: int
    last_modified: float
