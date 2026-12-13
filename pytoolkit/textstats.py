import math
import re
from collections import Counter


def words(text):
    return re.findall(r"[A-Za-z']+", text.lower())


def word_count(text):
    return len(words(text))


def most_common_words(text, n=3):
    return Counter(words(text)).most_common(n)


def reading_time_minutes(text, wpm=200):
    count = word_count(text)
    return math.ceil(count / wpm) if count else 0
