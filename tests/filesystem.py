import os
import tempfile
from collections.abc import Iterator
from contextlib import contextmanager


@contextmanager
def isolated_filesystem() -> Iterator[None]:
    """Run a test inside a temporary working directory.

    Typer 0.16+ replaced Click's CliRunner and dropped ``isolated_filesystem``.
    This helper keeps init tests from writing project folders into the repo.
    """
    previous = os.getcwd()
    with tempfile.TemporaryDirectory() as directory:
        os.chdir(directory)
        try:
            yield
        finally:
            os.chdir(previous)
