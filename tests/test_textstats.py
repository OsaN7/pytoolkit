from pytoolkit.textstats import (
    most_common_words,
    reading_time_minutes,
    word_count,
    words,
)


def test_words_lowercases_and_strips_punctuation():
    assert words("Hello, World!") == ["hello", "world"]


def test_word_count():
    assert word_count("one two three") == 3
    assert word_count("") == 0


def test_most_common_words():
    assert most_common_words("a b a c b a", 2) == [("a", 3), ("b", 2)]


def test_reading_time_rounds_up():
    assert reading_time_minutes("word " * 400) == 2
    assert reading_time_minutes("word " * 401) == 3


def test_reading_time_of_empty_text_is_zero():
    assert reading_time_minutes("") == 0
