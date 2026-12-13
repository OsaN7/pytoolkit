import pytest

from pytoolkit.strings import (
    camel_to_snake,
    is_palindrome,
    slugify,
    snake_to_camel,
    truncate,
)


def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_accents_and_spaces():
    assert slugify("  Café  déjà ") == "cafe-deja"


def test_camel_to_snake():
    assert camel_to_snake("myVariableName") == "my_variable_name"


def test_snake_to_camel():
    assert snake_to_camel("my_variable_name") == "myVariableName"


def test_truncate_long_text():
    assert truncate("hello world", 8) == "hello..."


def test_truncate_short_text_unchanged():
    assert truncate("hi", 8) == "hi"


def test_truncate_rejects_tiny_length():
    with pytest.raises(ValueError):
        truncate("hello", 2)


def test_is_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("hello")
