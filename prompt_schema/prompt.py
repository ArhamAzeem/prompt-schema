from string import Formatter
from typing import Any

from .exceptions import MissingVariableError, UnknownVariableError
from .version import PromptVersion


class Prompt:
    def __init__(
        self,
        template: str,
        required: list[str] | None = None,
        version: str = "1.0",
        strict: bool = False,
    ):
        self.template = template
        self.version = PromptVersion(version=version)
        self.strict = strict
        self._detected = self._detect_variables(template)
        self.required = set(required) if required is not None else set(self._detected)

    def render(self, **kwargs: Any) -> str:
        provided = set(kwargs)
        needed = self.required | self._detected

        missing = needed - provided
        if missing:
            raise MissingVariableError(
                f"Missing required variable(s): {', '.join(sorted(missing))}"
            )

        if self.strict:
            unknown = provided - self._detected
            if unknown:
                raise UnknownVariableError(
                    f"Unknown variable(s): {', '.join(sorted(unknown))}"
                )

        values = {key: value for key, value in kwargs.items() if key in self._detected}
        return self.template.format(**values)

    def meta(self) -> dict[str, object]:
        return {
            "version": self.version.version,
            "created_at": self.version.created_at,
            "required": sorted(self.required),
            "detected_vars": sorted(self._detected),
        }

    @staticmethod
    def _detect_variables(template: str) -> set[str]:
        variables: set[str] = set()
        for _, field_name, _, _ in Formatter().parse(template):
            if not field_name:
                continue
            root_name = field_name.split(".", 1)[0].split("[", 1)[0]
            variables.add(root_name)
        return variables
