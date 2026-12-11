"""Filesystem durability helpers used by local state writers."""
from __future__ import annotations

import os
from pathlib import Path


def fsync_directory(path: Path) -> None:
    """Sync a directory entry where Python can open directories.

    Windows still uses a same-directory replacement after the caller flushes
    the file. Its CRT does not permit directories to be opened by os.open().
    """
    if os.name == "nt":
        return
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
