import pytest

from prompt_schema import MissingVariableError, Prompt, UnknownVariableError


def test_render_replaces_template_variables():
    prompt = Prompt("Write a {tone} summary of {topic}.")

    assert prompt.render(tone="short", topic="testing") == "Write a short summary of testing."


def test_missing_variables_raise_package_error():
    prompt = Prompt("Hello {name}")

    with pytest.raises(MissingVariableError, match="name"):
        prompt.render()


def test_non_strict_mode_ignores_extra_variables():
    prompt = Prompt("Hello {name}")

    assert prompt.render(name="Ada", unused=True) == "Hello Ada"


def test_strict_mode_rejects_unknown_variables():
    prompt = Prompt("Hello {name}", strict=True)

    with pytest.raises(UnknownVariableError, match="unused"):
        prompt.render(name="Ada", unused=True)


def test_detects_format_specs_and_reuses_python_formatting():
    prompt = Prompt("Score: {score:.2f}")

    assert prompt.render(score=9) == "Score: 9.00"


def test_meta_is_stable_and_sorted():
    prompt = Prompt("{b} {a}", required=["z", "a"], version="2.0")

    assert prompt.meta()["version"] == "2.0"
    assert prompt.meta()["required"] == ["a", "z"]
    assert prompt.meta()["detected_vars"] == ["a", "b"]
