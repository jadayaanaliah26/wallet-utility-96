import os
from typing import Any, Dict, Optional

DEFAULT_CONFIG = {
    "NETWORK": "mainnet",
    "RPC_URL": "https://rpc.mainnet.gateway",
    "TIMEOUT": 30,
    "RETRY_ATTEMPTS": 3
}

class ConfigLoader:
    def __init__(self, overrides: Optional[Dict[str, Any]] = None):
        self._config = DEFAULT_CONFIG.copy()
        if overrides:
            self._config.update(overrides)

    def get(self, key: str) -> Any:
        env_val = os.getenv(f"WALLET_{key}")
        if env_val:
            return self._cast_value(key, env_val)
        return self._config.get(key)

    def _cast_value(self, key: str, value: str) -> Any:
        target_type = type(DEFAULT_CONFIG.get(key, str))
        try:
            return target_type(value)
        except (ValueError, TypeError):
            return value

def load_config(overrides: Optional[Dict[str, Any]] = None) -> ConfigLoader:
    return ConfigLoader(overrides)