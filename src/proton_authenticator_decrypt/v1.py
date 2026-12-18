from base64 import b64decode

from argon2.low_level import Type, hash_secret_raw
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

AAD = b"proton.authenticator.export.v1"
SALT_SIZE = 16
NONCE_SIZE = 12
TAG_SIZE = 16


class ExportV1:
    """
    A version 1 password-protected export.
    """

    def __init__(self, data: dict) -> None:
        """
        Parse and validate the export data.

        Raises ValueError if it is invalid.
        """
        try:
            self.salt = b64decode(data["salt"], validate=True)
            content = b64decode(data["content"], validate=True)
        except (ValueError, KeyError, TypeError) as error:
            raise ValueError("Malformed export file") from error

        if len(self.salt) != SALT_SIZE:
            raise ValueError("Invalid salt length")

        if len(content) < NONCE_SIZE + TAG_SIZE:
            raise ValueError("Invalid encrypted content length")

        self.nonce = content[:NONCE_SIZE]
        self.ciphertext = content[NONCE_SIZE:]

    def decrypt(self, password: str) -> bytes:
        """
        Return the decrypted content.

        Raises ValueError if decryption fails.
        """
        key = hash_secret_raw(
            secret=password.encode("utf-8"),
            salt=self.salt,
            time_cost=2,
            memory_cost=19 * 1024,  # In KiB (19 MiB)
            parallelism=1,
            hash_len=32,  # 256-bit key, for AES-256
            type=Type.ID,
            version=19,
        )

        try:
            return AESGCM(key).decrypt(self.nonce, self.ciphertext, AAD)
        except InvalidTag as error:
            raise ValueError("Invalid password or corrupted export") from error
