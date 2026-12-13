import pytest

from pytoolkit.roman import from_roman, to_roman


def test_to_roman():
    assert to_roman(1994) == "MCMXCIV"
    assert to_roman(4) == "IV"
    assert to_roman(3999) == "MMMCMXCIX"


def test_from_roman():
    assert from_roman("MCMXCIV") == 1994
    assert from_roman("iv") == 4


def test_round_trip():
    for n in (1, 9, 14, 40, 90, 400, 1234, 3999):
        assert from_roman(to_roman(n)) == n


def test_to_roman_out_of_range():
    for n in (0, -1, 4000):
        with pytest.raises(ValueError):
            to_roman(n)


def test_from_roman_rejects_non_canonical_forms():
    with pytest.raises(ValueError):
        from_roman("IIII")


def test_from_roman_rejects_garbage():
    for text in ("", "ABC", "12"):
        with pytest.raises(ValueError):
            from_roman(text)
