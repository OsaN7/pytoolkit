from pytoolkit.validate import is_email, is_hex_color, is_strong_password, is_url


def test_is_email():
    assert is_email("asha@example.com")
    assert not is_email("nope")
    assert not is_email(None)


def test_is_url():
    assert is_url("https://example.com/path?q=1")
    assert is_url("http://localhost:8000")
    assert not is_url("not a url")
    assert not is_url("ftp://example.com")


def test_is_hex_color():
    assert is_hex_color("#fff")
    assert is_hex_color("#A1B2C3")
    assert not is_hex_color("fff")
    assert not is_hex_color("#ggg")
    assert not is_hex_color("#12345")


def test_is_strong_password():
    assert is_strong_password("Abcdef12")
    assert not is_strong_password("abcdefgh")
    assert not is_strong_password("Ab1")


def test_strong_password_custom_length():
    assert not is_strong_password("Abcdef12", min_length=12)
