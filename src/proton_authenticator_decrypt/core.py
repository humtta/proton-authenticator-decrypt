from json import loads
from pathlib import Path
from typing import Protocol

from .v1 import ExportV1


class Export(Protocol):
    """
    Interface that every export version must implement.
    """

    def __init__(self, data: dict) -> None:
        """
        Parse and validate the export data.
        """
        ...

    def decrypt(self, password: str) -> bytes:
        """
        Return the decrypted content.
        """
        ...


EXPORT_VERSIONS: dict[int, type[Export]] = {1: ExportV1}


def load_export(path: Path) -> Export:
    """
    Read an export file and parse it according to its version.
    """
    try:
        data = loads(path.read_text(encoding="utf-8"))
        version = data["version"]
    except (ValueError, KeyError, TypeError) as error:
        raise ValueError("Malformed export file") from error

    if type(version) is not int or version not in EXPORT_VERSIONS:
        raise ValueError(f"Unsupported export version: {version!r}")

    return EXPORT_VERSIONS[version](data)


def write_file(path: Path, data: bytes) -> None:
    """
    Write data to a new file.
    """
    with path.open("xb") as file:
        file.write(data)
