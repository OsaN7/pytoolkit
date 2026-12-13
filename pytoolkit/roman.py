_VALUES = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]
_NUMERALS = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def to_roman(n):
    if not 0 < n < 4000:
        raise ValueError("n must be between 1 and 3999")
    out = ""
    for value, symbol in _VALUES:
        while n >= value:
            out += symbol
            n -= value
    return out


def from_roman(text):
    text = text.upper()
    if not text or any(c not in _NUMERALS for c in text):
        raise ValueError("not a valid roman numeral")
    total = 0
    for current, following in zip(text, text[1:] + " "):
        value = _NUMERALS[current]
        if following in _NUMERALS and _NUMERALS[following] > value:
            total -= value
        else:
            total += value
    if to_roman(total) != text:
        raise ValueError("not a valid roman numeral")
    return total
