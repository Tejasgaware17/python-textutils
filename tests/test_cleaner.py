import pytest

from textutils import normalize_whitespace, to_lowercase


@pytest.mark.parametrize("text, expected", [
    ("Hello   World", "Hello World"),
    ("", ""),
    (" \t\n", ""),
    ("\tHello,\n\nWORLD!  ", "Hello, WORLD!"),
    ("one\u00a0two", "one two"),
])
def test_normalize_whitespace(text, expected):
    assert normalize_whitespace(text) == expected


@pytest.mark.parametrize("text, expected", [
    ("HELLO", "hello"),
    ("", ""),
    (" \t\n", " \t\n"),
    ("PyThOn  3.9!", "python  3.9!"),
    ("CAFÉ", "café"),
])
def test_to_lowercase(text, expected):
    assert to_lowercase(text) == expected
