# Development

## Setup

```bash
./build.sh
pip install -e ".[dev]"
```

Or use `nix-shell`, which does the same.

## Testing and Linting

```bash
pytest
ruff check .
```

Both run in CI on every push (`.github/workflows/ci.yml`).

## Releasing

Publishing a GitHub release uploads the package to PyPI
(`.github/workflows/publish.yml`). To build locally:

```bash
./build.sh
pip install build
python -m build
```
