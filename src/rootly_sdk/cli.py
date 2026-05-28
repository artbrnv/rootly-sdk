"""Command-line interface for rootly-sdk."""

from __future__ import annotations

from .disk import count_free_space, list_root_free_space


def main() -> None:
    """Run the rootly-free-space CLI."""
    per_root = list_root_free_space()
    for root, free_bytes in per_root.items():
        print(f"{root} : {free_bytes} bytes free")

    total = count_free_space()
    print(f"Total free space across roots: {total} bytes")


if __name__ == "__main__":
    main()
