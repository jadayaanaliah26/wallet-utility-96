import os
import json
from typing import Any, Dict

class ConfigLoader:
    DEFAULTS = {
        "network": "mainnet",
        "timeout": 30,
        "retry_attempts": 3
    }

    def __init__(self, config_path: str = "config.json"):
        self.path = config_path
        self.data = self._load()

    def _load(self) -> Dict[str, Any]:
        config = self.DEFAULTS.copy()
        if os.path.exists(self.path):
            with open(self.path, "r") as f:
                try:
                    file_data = json.load(f)
                    config.update(file_data)
                except json.JSONDecodeError:
                    pass
        return config

    def get(self, key: str, default: Any = None) -> Any:
        return self.data.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self.data[key]