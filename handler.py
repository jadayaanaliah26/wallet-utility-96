import hashlib
import hmac
import secrets
from typing import Optional

def generate_wallet_seed(length: int = 32) -> str:
    return secrets.token_hex(length)

def compute_hmac_signature(key: str, message: str) -> str:
    return hmac.new(
        key.encode('utf-8'),
        message.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def validate_address_format(address: str, prefix: str = '0x') -> bool:
    if not address.startswith(prefix):
        return False
    return len(address) == 42 and all(c in '0123456789abcdefABCDEF' for c in address[2:])

def format_crypto_amount(amount: float, decimals: int = 8) -> str:
    return f"{amount:.{decimals}f}"

def mask_private_key(key: str) -> str:
    if len(key) < 8:
        return "****"
    return f"{key[:4]}{'*' * (len(key) - 8)}{key[-4:]}"