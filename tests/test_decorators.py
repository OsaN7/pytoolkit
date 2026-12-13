import pytest

from pytoolkit.decorators import memoize, retry, timed


def test_retry_succeeds_after_failures():
    calls = []

    @retry(times=3)
    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise RuntimeError("fail")
        return "ok"

    assert flaky() == "ok"
    assert len(calls) == 3


def test_retry_raises_the_last_error():
    @retry(times=2)
    def always_fails():
        raise ValueError("nope")

    with pytest.raises(ValueError):
        always_fails()


def test_retry_only_catches_listed_exceptions():
    @retry(times=3, exceptions=(KeyError,))
    def wrong_error():
        raise ValueError("x")

    with pytest.raises(ValueError):
        wrong_error()


def test_retry_rejects_bad_times():
    with pytest.raises(ValueError):
        retry(times=0)


def test_memoize_caches_results():
    calls = []

    @memoize
    def square(n):
        calls.append(n)
        return n * n

    assert square(4) == 16
    assert square(4) == 16
    assert calls == [4]


def test_memoize_handles_keyword_arguments():
    @memoize
    def add(a, b=0):
        return a + b

    assert add(1, b=2) == 3
    assert add(1, b=2) == 3


def test_timed_returns_result_and_duration():
    @timed
    def add(a, b):
        return a + b

    result, seconds = add(1, 2)
    assert result == 3
    assert seconds >= 0
