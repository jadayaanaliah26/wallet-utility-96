import hashlib
import hmac
import secrets
from typing import Optional

def generate_nonce(length: int = 16) -> str:
    return secrets.token_hex(length)

def sign_payload(secret: str, message: str) -> str:
    return hmac.new(
        secret.encode(),
        message.encode(),
        hashlib.sha256
    ).hexdigest()

def validate_address_format(address: str, prefix: str = '0x') -> bool:
    if not address.startswith(prefix):
        return False
    return len(address) == 42 and all(c in '0123456789abcdefABCDEF' for c in address[2:])

def format_amount(amount: float, decimals: int = 8) -> str:
    return f"{amount:.{decimals}f}".rstrip('0').rstrip('.')

def mask_key(key: str, visible_chars: int = 4) -> str:
    if len(key) <= visible_chars * 2:
        return "*" * len(key)
    return f"{key[:visible_chars]}...{key[-visible_chars:]}"