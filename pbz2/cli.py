"""pbz2 CLI."""

from __future__ import annotations

from importlib import metadata
from pathlib import Path

import typer

from .reader import iter_lines

app = typer.Typer(help="Stream `.bz2` files via pbzip2.")


def _version() -> str:
    try:
        return metadata.version("pbz2")
    except metadata.PackageNotFoundError:
        return "0+unknown"


def _version_callback(value: bool) -> None:
    """Print `pbz2 X.Y.Z` on one plain line and exit."""
    if value:
        typer.echo(f"pbz2 {_version()}")
        raise typer.Exit()


@app.callback()
def _root(
    version: bool = typer.Option(
        False,
        "--version",
        "-V",
        callback=_version_callback,
        is_eager=True,
        help="Show the installed pbz2 version and exit.",
    ),
) -> None:
    pass


@app.command()
def count(path: Path) -> None:
    """Count lines in a `.bz2` file."""
    n = sum(1 for _ in iter_lines(path))
    typer.echo(n)


@app.command()
def head(path: Path, n: int = typer.Option(10, "-n", help="Number of lines.")) -> None:
    """Print the first N lines of a `.bz2` file."""
    for i, line in enumerate(iter_lines(path)):
        if i >= n:
            break
        typer.echo(line)
