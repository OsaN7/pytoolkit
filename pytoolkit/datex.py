from datetime import timedelta


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def days_between(a, b):
    return abs((b - a).days)


def age_on(born, today):
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))


def is_weekend(day):
    return day.weekday() >= 5


def add_business_days(start, days):
    step = 1 if days >= 0 else -1
    remaining = abs(days)
    current = start
    while remaining:
        current += timedelta(days=step)
        if current.weekday() < 5:
            remaining -= 1
    return current
