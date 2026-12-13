import pytest

from pytoolkit.units import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    kg_to_lb,
    km_to_miles,
    lb_to_kg,
    miles_to_km,
)


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(100) == 212
    assert celsius_to_fahrenheit(0) == 32


def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == pytest.approx(100)


def test_km_to_miles():
    assert km_to_miles(10) == pytest.approx(6.21371, rel=1e-5)


def test_distance_round_trip():
    assert miles_to_km(km_to_miles(42)) == pytest.approx(42)


def test_weight_round_trip():
    assert lb_to_kg(kg_to_lb(70)) == pytest.approx(70)
