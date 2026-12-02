import time
import functools
import requests
from typing import Callable, Any

def retry_on_failure(max_retries: int = 3, delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except (requests.RequestException, ConnectionError) as e:
                    last_exception = e
                    time.sleep(delay * (2 ** attempt))
            raise last_exception
        return wrapper
    return decorator

@retry_on_failure(max_retries=3, delay=2.0)
def fetch_wallet_balance(api_url: str) -> dict:
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    return response.json()