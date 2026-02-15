import yaml
from pathlib import Path

class Config:
    _data = None

    @classmethod
    def load(cls, path: str = "config/config.yaml"):
        if cls._data is None:
            with open(Path(path), "r", encoding="utf-8") as f:
                cls._data = yaml.safe_load(f)
        return cls._data
