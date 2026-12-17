from pathlib import Path
from typing import Annotated

from typer import Argument, Typer

cli = Typer(add_completion=False)

InputPath = Annotated[
    Path, Argument(exists=True, dir_okay=False, help="Encrypted export file.")
]

OutputPath = Annotated[
    Path, Argument(exists=False, help="Decrypted output file, must not exist.")
]


@cli.command()
def main(input: InputPath, output: OutputPath) -> None:
    """
    Decrypt a password-protected Proton Authenticator export.
    """
