# prompt-schema

Runtime prompt validation and versioning for Python LLM applications.

`prompt-schema` lets you define prompt templates, validate required variables before rendering, reject unexpected variables in strict mode, and attach simple version metadata to each prompt.

## Installation

```bash
pip install prompt-schema
```

For local development:

```bash
pip install -e ".[dev]"
```

## Quick Start

```python
from prompt_schema import Prompt

prompt = Prompt(
    "Write a {tone} product summary for {audience}.",
    version="1.0",
    strict=True,
)

text = prompt.render(tone="friendly", audience="developers")
print(text)
```

Output:

```text
Write a friendly product summary for developers.
```

## API

### `Prompt(template, required=None, version="1.0", strict=False)`

Creates a prompt template.

- `template`: A Python format string, for example `"Hello {name}"`.
- `required`: Optional list of additional required variable names. Template variables are always required for rendering.
- `version`: A string stored in prompt metadata.
- `strict`: When `True`, rendering raises `UnknownVariableError` for variables not used by the template.

### `render(**kwargs)`

Validates variables and returns the rendered prompt string.

```python
prompt = Prompt("Summarize {topic} in {words:d} words.")
prompt.render(topic="agents", words=50)
```

### `meta()`

Returns prompt metadata:

```python
{
    "version": "1.0",
    "created_at": "2026-05-25T11:00:00+00:00",
    "required": ["topic"],
    "detected_vars": ["topic"],
}
```

## Exceptions

```python
from prompt_schema import MissingVariableError, UnknownVariableError
```

- `MissingVariableError`: Raised when required or template variables are missing.
- `UnknownVariableError`: Raised in strict mode when extra variables are provided.

## Development

Run tests:

```bash
python -m pytest
```

Build distribution files:

```bash
python -m build
```

Check the built package metadata:

```bash
python -m twine check dist/*
```

## License

MIT
