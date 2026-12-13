import pytest

from pytoolkit.cache import LRUCache


def test_get_returns_default_for_missing_key():
    assert LRUCache(2).get("x", "none") == "none"


def test_evicts_least_recently_used():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")
    cache.put("c", 3)
    assert "b" not in cache
    assert "a" in cache and "c" in cache


def test_put_updates_existing_key():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("a", 2)
    assert cache.get("a") == 2
    assert len(cache) == 1


def test_rejects_zero_capacity():
    with pytest.raises(ValueError):
        LRUCache(0)
