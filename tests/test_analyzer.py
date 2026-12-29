import pytest

from textutils.analyzer import word_count


@pytest.mark.parametrize("text, expected", [
    ("", 0),
    (" \t\n", 0),
    ("one", 1),
    ("  one\ttwo\nthree  ", 3),
    ("Hello,world!", 1),
    ("café\u00a0au lait", 3),
])
def test_word_count_uses_whitespace_boundaries(text, expected):
    assert word_count(text) == expected
