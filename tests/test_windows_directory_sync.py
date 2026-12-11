"""Windows does not support opening directories with os.open()."""
from __future__ import annotations

import errno
import os
from pathlib import Path
from types import SimpleNamespace

import pytest

from docmancer.cli.managed_block import upsert_block
from docmancer.core import filesystem
from docmancer.memory.context_engine import _atomic_text
from docmancer.memory.tree.store import _atomic_write, _unlink_durable

BEGIN = "<!-- docmancer:start -->"
END = "<!-- docmancer:end -->"


def _reject_directory_open(monkeypatch: pytest.MonkeyPatch) -> None:
    real_open = os.open

    def open_file_only(path, flags, *args, **kwargs):
        if isinstance(path, (str, Path)) and Path(path).is_dir():
            raise PermissionError(errno.EACCES, "Cannot open directory", path)
        return real_open(path, flags, *args, **kwargs)

    monkeypatch.setattr(filesystem, "os", SimpleNamespace(name="nt", open=open_file_only, O_RDONLY=os.O_RDONLY))


def test_windows_managed_block_keeps_backup_and_user_text(tmp_path, monkeypatch):
    target = tmp_path / "AGENTS.md"
    target.write_bytes(b"User notes\n")
    _reject_directory_open(monkeypatch)

    action, backup = upsert_block(target, "Installed", begin=BEGIN, end=END)

    assert action == "appended"
    assert backup.read_bytes() == b"User notes\n"
    assert target.read_text(encoding="utf-8") == f"User notes\n\n{BEGIN}\nInstalled\n{END}\n"


@pytest.mark.parametrize(
    "write", [_atomic_write, lambda path, data: _atomic_text(path, data.decode("utf-8"))],
    ids=["memory-tree", "context-engine"],
)
def test_windows_memory_write_preserves_content(tmp_path, monkeypatch, write):
    target = tmp_path / "memory.md"
    target.write_bytes(b"old\n")
    _reject_directory_open(monkeypatch)

    write(target, b"new\n")

    assert target.read_text(encoding="utf-8") == "new\n"
    assert list(tmp_path.iterdir()) == [target]


def test_windows_memory_unlink(tmp_path, monkeypatch):
    target = tmp_path / "memory.md"
    target.touch()
    _reject_directory_open(monkeypatch)

    _unlink_durable(target)

    assert not target.exists()


@pytest.mark.parametrize("sync_fails", [False, True])
def test_posix_directory_sync_keeps_error_and_close_semantics(tmp_path, monkeypatch, sync_fails):
    calls = []

    def fsync(descriptor):
        calls.append(("fsync", descriptor))
        if sync_fails:
            raise OSError(errno.EIO, "Directory sync failed")

    monkeypatch.setattr(filesystem, "os", SimpleNamespace(
        name="posix",
        O_RDONLY=os.O_RDONLY,
        open=lambda path, flags: calls.append(("open", path, flags)) or 42,
        fsync=fsync,
        close=lambda descriptor: calls.append(("close", descriptor)),
    ))

    if sync_fails:
        with pytest.raises(OSError, match="Directory sync failed"):
            filesystem.fsync_directory(tmp_path)
    else:
        filesystem.fsync_directory(tmp_path)

    assert calls == [("open", tmp_path, os.O_RDONLY), ("fsync", 42), ("close", 42)]
