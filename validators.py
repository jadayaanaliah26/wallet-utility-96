import re
from typing import Union

ADDRESS_PATTERNS = {
    'btc': r'^(1|3|bc1)[a-zA-HJ-NP-Z0-9]{25,59}$',
    'eth': r'^0x[a-fA-F0-9]{40}$',
    'sol': r'^[1-9A-HJ-NP-Za-km-z]{32,44}$'
}

def validate_address(address: str, chain: str) -> bool:
    pattern = ADDRESS_PATTERNS.get(chain.lower())
    if not pattern:
        raise ValueError(f'unsupported chain: {chain}')
    return bool(re.match(pattern, address))

def sanitize_amount(amount: Union[str, float, int]) -> float:
    try:
        value = float(amount)
        if value < 0:
            raise ValueError('negative amount')
        return round(value, 8)
    except (ValueError, TypeError):
        raise ValueError('invalid numeric format')

def validate_transaction_hex(tx_hash: str) -> bool:
    return bool(re.fullmatch(r'[a-fA-F0-9]{64}', tx_hash))