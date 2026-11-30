class WalletError(Exception):
    """Base exception for wallet-utility-96"""


class InsufficientFundsError(WalletError):
    """Raised when transaction amount exceeds balance"""


class ConnectionTimeoutError(WalletError):
    """Raised when network node fails to respond"""


class InvalidAddressError(WalletError):
    """Raised when address format validation fails"""


class DecryptionError(WalletError):
    """Raised when private key decryption fails"""


class TransactionBroadcastError(WalletError):
    """Raised when node rejects signed transaction"""


def handle_wallet_exception(e: Exception) -> str:
    if isinstance(e, InsufficientFundsError):
        return "Insufficient balance for transaction"
    if isinstance(e, ConnectionTimeoutError):
        return "Node connection timeout"
    if isinstance(e, InvalidAddressError):
        return "Malformatted wallet address"
    if isinstance(e, DecryptionError):
        return "Key decryption failed"
    if isinstance(e, TransactionBroadcastError):
        return "Network broadcast rejection"
    return "Unknown system error"