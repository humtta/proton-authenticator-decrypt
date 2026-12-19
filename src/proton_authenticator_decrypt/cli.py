from argparse import ArgumentParser, ArgumentTypeError
from getpass import getpass
from pathlib import Path
from typing import Annotated

from typer import Argument, Exit, Typer, echo, prompt

from .core import load_export, write_file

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
    try:
        export = load_export(input)
        password = prompt("Password", hide_input=True)
        write_file(output, export.decrypt(password))
    except (ValueError, OSError) as error:
        echo(f"Error: {error}", err=True)
        raise Exit(code=1) from error

    echo(f"Successfully decrypted: {output}")


def _input_path(value: str) -> Path:
    """
    Parse and validate the input file path.
    """
    path = Path(value)

    if not path.exists():
        raise ArgumentTypeError(f"file does not exist: {value!r}")

    if not path.is_file():
        raise ArgumentTypeError(f"not a file: {value!r}")

    return path


def _output_path(value: str) -> Path:
    """
    Parse and validate the output file path.
    """
    path = Path(value)

    if path.exists():
        raise ArgumentTypeError(f"file already exists: {value!r}")

    return path


def _build_parser() -> ArgumentParser:
    """
    Build the CLI argument parser.
    """
    parser = ArgumentParser(
        description="Decrypt a password-protected Proton Authenticator export."
    )

    parser.add_argument("input", type=_input_path, help="encrypted export file")
    parser.add_argument("output", type=_output_path, help="decrypted output file")

    return parser


def run() -> int:
    """
    Run the CLI and return the exit status code.
    """
    parser = _build_parser()
    args = parser.parse_args()

    try:
        export = load_export(args.input)
        password = getpass("Password: ")
        write_file(args.output, export.decrypt(password))
    except (ValueError, OSError) as error:
        parser.error(str(error))

    return 0
