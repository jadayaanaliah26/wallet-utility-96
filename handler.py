import hashlib
import hmac
import time
from typing import Dict, Any, Optional

class CryptoHandler:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret.encode('utf-8')

    def generate_signature(self, payload: str) -> str:
        return hmac.new(
            self.api_secret,
            payload.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def format_request_headers(self, payload: str) -> Dict[str, str]:
        return {
            'X-API-KEY': self.api_key,
            'X-SIGNATURE': self.generate_signature(payload),
            'X-TIMESTAMP': str(int(time.time() * 1000))
        }

    @staticmethod
    def sanitize_wallet_address(address: str) -> str:
        return address.strip().lower()

    @staticmethod
    def validate_amount(amount: Any) -> float:
        try:
            value = float(amount)
            if value < 0:
                raise ValueError('Negative amount')
            return value
        except (TypeError, ValueError):
            raise ValueError('Invalid numeric format for crypto amount')

    def process_transaction(self, tx_data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'recipient': self.sanitize_wallet_address(tx_data.get('to', '')),
            'amount': self.validate_amount(tx_data.get('amount', 0)),
            'processed_at': time.time()
        }