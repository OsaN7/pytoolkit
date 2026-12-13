# pytoolkit

A small, tested collection of everyday Python utility functions.
No dependencies. Python 3.9+.

## Modules

| Module | What it provides |
|--------|------------------|
| `strings` | `slugify`, `camel_to_snake`, `snake_to_camel`, `truncate`, `is_palindrome` |
| `mathx` | `is_prime`, `prime_factors`, `lcm`, `clamp`, `mean` |
| `listx` | `chunk`, `flatten`, `unique`, `partition`, `rotate` |
| `dictx` | `merge`, `deep_merge`, `invert`, `pick`, `omit`, `group_by` |
| `datex` | `is_leap_year`, `days_between`, `age_on`, `add_business_days` |
| `validate` | `is_email`, `is_url`, `is_hex_color`, `is_strong_password` |
| `decorators` | `retry`, `memoize`, `timed` |
| `cache` | `LRUCache` |
| `textstats` | `word_count`, `most_common_words`, `reading_time_minutes` |
| `colors` | `hex_to_rgb`, `rgb_to_hex` |
| `units` | temperature, distance and weight conversions |
| `roman` | `to_roman`, `from_roman` |

## Example

    from pytoolkit.strings import slugify
    from pytoolkit.listx import chunk

    slugify("Hello, World!")      # "hello-world"
    chunk([1, 2, 3, 4, 5], 2)     # [[1, 2], [3, 4], [5]]

## Run the tests

    pip install pytest
    pytest
