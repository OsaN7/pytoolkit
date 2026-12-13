def hex_to_rgb(value):
    value = value.lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    if len(value) != 6:
        raise ValueError("expected a 3 or 6 digit hex color")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(r, g, b):
    for channel in (r, g, b):
        if not 0 <= channel <= 255:
            raise ValueError("channels must be between 0 and 255")
    return f"#{r:02x}{g:02x}{b:02x}"
