import pytest

from pytoolkit.mathx import clamp, is_prime, lcm, mean, prime_factors


def test_is_prime_true():
    assert all(is_prime(n) for n in (2, 3, 5, 97))


def test_is_prime_false():
    assert not any(is_prime(n) for n in (-3, 0, 1, 4, 100))


def test_prime_factors():
    assert prime_factors(360) == [2, 2, 2, 3, 3, 5]
    assert prime_factors(97) == [97]
    assert prime_factors(1) == []


def test_lcm():
    assert lcm(4, 6) == 12
    assert lcm(0, 5) == 0


def test_clamp():
    assert clamp(15, 0, 10) == 10
    assert clamp(-3, 0, 10) == 0
    assert clamp(5, 0, 10) == 5


def test_clamp_rejects_bad_range():
    with pytest.raises(ValueError):
        clamp(1, 10, 0)


def test_mean():
    assert mean([1, 2, 3, 4]) == 2.5


def test_mean_of_empty_raises():
    with pytest.raises(ValueError):
        mean([])
