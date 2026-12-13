import pytest

from solution import chunk_text


def test_basic():
    assert chunk_text("abcdefghij", size=5, overlap=2) == ["abcde", "defgh", "ghij"]


def test_empty():
    assert chunk_text("") == []


def test_short_text():
    assert chunk_text("abc", size=600, overlap=100) == ["abc"]


def test_bad_size():
    with pytest.raises(ValueError):
        chunk_text("abc", size=0, overlap=0)