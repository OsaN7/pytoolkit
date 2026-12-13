import re

_EMAIL = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")
_URL = re.compile(r"^https?://[^\s/$.?#].[^\s]*$")
_HEX_COLOR = re.compile(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})")


def is_email(value):
    return isinstance(value, str) and bool(_EMAIL.match(value))


def is_url(value):
    return isinstance(value, str) and bool(_URL.match(value))


def is_hex_color(value):
    return isinstance(value, str) and bool(_HEX_COLOR.fullmatch(value))


def is_strong_password(value, min_length=8):
    if not isinstance(value, str) or len(value) < min_length:
        return False
    return (
        any(c.islower() for c in value)
        and any(c.isupper() for c in value)
        and any(c.isdigit() for c in value)
    )
