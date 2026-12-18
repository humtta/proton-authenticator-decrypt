from base64 import b64decode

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
