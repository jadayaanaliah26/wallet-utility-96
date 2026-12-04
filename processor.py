import re

class WalletProcessor:
    ADDRESS_PATTERN = re.compile(r'^0x[a-fA-F0-9]{40}$')

    def __init__(self, transactions):
        self.transactions = transactions

    def validate(self, tx):
        if not isinstance(tx.get('amount'), (int, float)) or tx['amount'] <= 0:
            return False
        if not self.ADDRESS_PATTERN.match(tx.get('address', '')):
            return False
        return True

    def process(self):
        results = []
        for tx in self.transactions:
            if self.validate(tx):
                results.append({'status': 'success', 'data': tx})
            else:
                results.append({'status': 'invalid', 'data': tx})
        return results

if __name__ == '__main__':
    raw_data = [
        {'address': '0x1234567890123456789012345678901234567890', 'amount': 1.5},
        {'address': 'invalid_addr', 'amount': 0.1}
    ]
    processor = WalletProcessor(raw_data)
    print(processor.process())