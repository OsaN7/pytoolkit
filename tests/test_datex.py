from datetime import date

from pytoolkit.datex import (
    add_business_days,
    age_on,
    days_between,
    is_leap_year,
    is_weekend,
)


def test_is_leap_year():
    assert is_leap_year(2000)
    assert is_leap_year(2024)
    assert not is_leap_year(1900)
    assert not is_leap_year(2026)


def test_days_between_is_symmetric():
    a, b = date(2026, 1, 1), date(2026, 3, 1)
    assert days_between(a, b) == 59
    assert days_between(b, a) == 59


def test_age_before_and_on_birthday():
    born = date(2000, 6, 15)
    assert age_on(born, date(2026, 6, 14)) == 25
    assert age_on(born, date(2026, 6, 15)) == 26


def test_is_weekend():
    assert is_weekend(date(2026, 1, 3))
    assert not is_weekend(date(2026, 1, 5))


def test_add_business_days_skips_weekend():
    friday = date(2026, 1, 2)
    assert add_business_days(friday, 1) == date(2026, 1, 5)


def test_add_business_days_backwards():
    monday = date(2026, 1, 5)
    assert add_business_days(monday, -1) == date(2026, 1, 2)


def test_add_business_days_from_weekend():
    saturday = date(2026, 1, 3)
    assert add_business_days(saturday, 1) == date(2026, 1, 5)
