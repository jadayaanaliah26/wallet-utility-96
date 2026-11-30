import re

def validate_address(address: str) -> bool:
    if not isinstance(address, str) or not (26 <= len(address) <= 42):
        return False
    return bool(re.match(r'^[a-zA-Z0-9]+$', address))

def validate_amount(amount: float) -> bool:
    return isinstance(amount, (int, float)) and amount > 0

def process_transaction(data: dict) -> dict:
    address = data.get("address")
    amount = data.get("amount")

    if not validate_address(address):
        raise ValueError(f"invalid wallet address: {address}")

    if not validate_amount(amount):
        raise ValueError(f"invalid transaction amount: {amount}")

    return {"status": "success", "address": address, "amount": amount}

def run_processing_loop(items: list):
    results = []
    for item in items:
        try:
            results.append(process_transaction(item))
        except (ValueError, TypeError):
            continue
    return results