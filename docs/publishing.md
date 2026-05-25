# Publishing Guide

This project uses Hatchling through `pyproject.toml`.

## 1. Prepare the Release

Update the version in `pyproject.toml`:

```toml
[project]
version = "0.1.1"
```

Run the test suite:

```bash
python -m pytest
```

## 2. Build the Package

Install build tools if needed:

```bash
pip install build twine
```

Build source and wheel distributions:

```bash
python -m build
```

Validate the generated files:

```bash
python -m twine check dist/*
```

## 3. Publish to TestPyPI

```bash
python -m twine upload --repository testpypi dist/*
```

Install from TestPyPI in a clean environment:

```bash
pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ prompt-schema
```

## 4. Publish to PyPI

```bash
python -m twine upload dist/*
```

## 5. Recommended Release Checklist

- Confirm tests pass.
- Confirm `README.md` renders correctly on PyPI.
- Confirm `LICENSE` is present and matches the `pyproject.toml` metadata.
- Confirm the version number was bumped.
- Confirm `dist/` only contains files for the current release.
- Tag the release in source control after publishing.
