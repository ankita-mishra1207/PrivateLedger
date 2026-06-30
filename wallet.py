import hashlib
import hmac
import secrets


class Wallet:
    def __init__(self, owner):
        self.owner = owner

        # Generate a random secret key
        self.private_key = secrets.token_hex(32)

        # Generate a public wallet address
        self.public_key = hashlib.sha256(
            self.private_key.encode()
        ).hexdigest()

    def sign_transaction(self, message):
        """
        Creates a digital signature for a transaction.
        """

        signature = hmac.new(
            self.private_key.encode(),
            message.encode(),
            hashlib.sha256
        ).hexdigest()

        return signature

    def verify_signature(self, message, signature):
        """
        Verifies that the signature matches.
        """

        expected = hmac.new(
            self.private_key.encode(),
            message.encode(),
            hashlib.sha256
        ).hexdigest()

        return expected == signature

    def get_address(self):
        return self.public_key