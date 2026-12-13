import pytest

from pytoolkit.colors import hex_to_rgb, rgb_to_hex


def test_hex_to_rgb():
    assert hex_to_rgb("#ff8800") == (255, 136, 0)


def test_short_hex_is_expanded():
    assert hex_to_rgb("#fff") == (255, 255, 255)


def test_rgb_to_hex():
    assert rgb_to_hex(255, 136, 0) == "#ff8800"


def test_round_trip():
    assert hex_to_rgb(rgb_to_hex(12, 34, 56)) == (12, 34, 56)


def test_bad_length_raises():
    with pytest.raises(ValueError):
        hex_to_rgb("#12")


def test_bad_digits_raise():
    with pytest.raises(ValueError):
        hex_to_rgb("#gggggg")


def test_out_of_range_channel_raises():
    with pytest.raises(ValueError):
        rgb_to_hex(256, 0, 0)
