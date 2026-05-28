"""Disk/root discovery and free-space helpers."""

from __future__ import annotations

import ctypes
import os
import shutil
from typing import Dict, List


def get_roots() -> List[str]:
    """Return filesystem roots for the current operating system.

    On Windows, this returns mounted drive roots (e.g. ``C:\\``).
    On Unix-like systems, this returns only ``/``.
    """
    if os.name != "nt":
        return [os.path.sep]

    # Ask Windows for all logical drive strings, returned as
    # something like "C:\\\x00D:\\\x00\x00".
    buffer_len = ctypes.windll.kernel32.GetLogicalDriveStringsW(0, None)
    if buffer_len == 0:
        return []

    buffer = ctypes.create_unicode_buffer(buffer_len)
    ctypes.windll.kernel32.GetLogicalDriveStringsW(buffer_len, buffer)
    drives = [drive for drive in buffer[:].split("\x00") if drive]
    return drives


def list_root_free_space() -> Dict[str, int]:
    """Return free bytes for each root drive/path."""
    result: Dict[str, int] = {}
    for root in get_roots():
        result[root] = shutil.disk_usage(root).free
    return result


def count_free_space() -> int:
    """Return total free bytes across all discovered roots."""
    return sum(list_root_free_space().values())
