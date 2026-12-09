import pytest

from wc_lib import top_words

INPUT = r"D:\dev\practice\d1_wordcount\input.txt"


def test_returns_list():
    assert isinstance(top_words(INPUT), list)


def test_first_item():
    assert top_words(INPUT)[0] == ("fox", 5)


def test_n():
    assert len(top_words(INPUT, 3)) == 3


def test_min_len():
    result = top_words(INPUT, 20, 5)
    for w, c in result:
        assert len(w) >= 5


def test_words_only():
    result = top_words(INPUT, 3, 3, True)
    assert isinstance(result[0], str)

def test_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        top_words("D:/dev/practice/d1_wordcount/这个文件不存在.txt")