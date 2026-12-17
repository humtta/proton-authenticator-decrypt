from typing import Protocol


class Export(Protocol):
    """
    Interface that every export version must implement.
    """

    def __init__(self, data: dict) -> None:
        """
        Parse and validate the export data.

        Raise ValueError if it is invalid.
        """
        ...

    def decrypt(self, password: str) -> bytes:
        """
        Return the decrypted content.

        Raise ValueError if decryption fails.
        """
        ...


EXPORT_VERSIONS: dict[int, type[Export]] = {}
