class Transaction:
    def __init__(self, sender_addr, recipient_addr, amount, signature=None, pubkey_hex=None):
        self.sender = sender_addr
        self.recipient = recipient_addr
        self.amount = amount
        self.signature = signature
        self.pubkey_hex = pubkey_hex  # so nodes can verify

    def to_dict(self):
        return {
            'sender': self.sender,
            'recipient': self.recipient,
            'amount': self.amount,
            'signature': self.signature,
            'pubkey_hex': self.pubkey_hex
        }

    def hash(self):
        return