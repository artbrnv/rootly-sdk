# rootly-sdk

`rootly-sdk` is a small Python library to count free disk space on filesystem roots (drive roots on Windows, `/` on Unix-like systems).

## Installation

```bash
pip install rootly-sdk
```

## Quick Start

```python
from rootly_sdk import count_free_space, list_root_free_space

total_free_bytes = count_free_space()
per_root = list_root_free_space()

print(total_free_bytes)
print(per_root)
```

## CLI

After installation, use:

```bash
rootly-free-space
```

Example output:

```text
/ : 2241304576 bytes free
Total free space across roots: 2241304576 bytes
```

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Publishing to PyPI

```bash
python -m pip install --upgrade build twine
python -m build
twine check dist/*
twine upload dist/*
```
