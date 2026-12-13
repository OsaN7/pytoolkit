def merge(*dicts):
    out = {}
    for d in dicts:
        out.update(d)
    return out


def deep_merge(a, b):
    out = dict(a)
    for key, value in b.items():
        if key in out and isinstance(out[key], dict) and isinstance(value, dict):
            out[key] = deep_merge(out[key], value)
        else:
            out[key] = value
    return out


def invert(d):
    return {value: key for key, value in d.items()}


def pick(d, keys):
    return {key: d[key] for key in keys if key in d}


def omit(d, keys):
    keys = set(keys)
    return {key: value for key, value in d.items() if key not in keys}


def group_by(items, key):
    groups = {}
    for item in items:
        groups.setdefault(key(item), []).append(item)
    return groups
