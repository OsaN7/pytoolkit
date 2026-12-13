from pytoolkit.dictx import deep_merge, group_by, invert, merge, omit, pick


def test_merge_later_wins():
    assert merge({"a": 1}, {"a": 2, "b": 3}) == {"a": 2, "b": 3}


def test_deep_merge_nested():
    a = {"a": {"x": 1, "y": 2}, "b": 1}
    b = {"a": {"y": 3, "z": 4}}
    assert deep_merge(a, b) == {"a": {"x": 1, "y": 3, "z": 4}, "b": 1}


def test_deep_merge_does_not_mutate_inputs():
    a = {"a": {"x": 1}}
    deep_merge(a, {"a": {"y": 2}})
    assert a == {"a": {"x": 1}}


def test_invert():
    assert invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}


def test_pick_ignores_missing_keys():
    assert pick({"a": 1, "b": 2, "c": 3}, ["a", "c", "z"]) == {"a": 1, "c": 3}


def test_omit():
    assert omit({"a": 1, "b": 2, "c": 3}, ["b"]) == {"a": 1, "c": 3}


def test_group_by():
    words = ["apple", "avocado", "banana"]
    assert group_by(words, lambda w: w[0]) == {
        "a": ["apple", "avocado"],
        "b": ["banana"],
    }
