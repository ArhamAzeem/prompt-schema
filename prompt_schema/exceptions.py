class MissingVariableError(Exception):
    """Raised when a prompt is rendered without required variables."""


class UnknownVariableError(Exception):
    """Raised when strict mode receives variables outside the template."""
