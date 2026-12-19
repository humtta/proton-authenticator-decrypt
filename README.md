# Proton Authenticator Decrypt

A CLI for decrypting password-protected Proton Authenticator exports.

## Requirements

- Python 3.15 or later.
- [`uv`] or [`pipx`].

## Installation

Install with `uv`:

```sh
uv tool install git+https://github.com/humtta/proton-authenticator-decrypt
```

Or with `pipx`:

```sh
pipx install git+https://github.com/humtta/proton-authenticator-decrypt
```

## Usage

Run `pad` with the encrypted export and the output file path:

```sh
pad encrypted-export.json decrypted-export.json
```

The program will prompt for the export password. Type it and press Enter. That’s
all.

## License

This project is licensed under the [MIT License].

[`uv`]: https://docs.astral.sh/uv
[`pipx`]: https://pipx.pypa.io
[mit license]: LICENSE.md
