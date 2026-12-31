from math import ceil


def remaining(header, age):
    lifetimes = {}
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        key = key.lower()
        if key in ('private', 'no-store', 'no-cache'):
            return 0
        if key in ('max-age', 's-maxage'):
            if not (value.isascii() and value.isdigit()):
                return 0
            try:
                lifetimes[key] = int(value)
            except ValueError:
                return 0
    ttl = lifetimes.get('s-maxage', lifetimes.get('max-age', 0))
    age = max(0, age)
    if age >= ttl:
        return 0
    # Rounding age up rounds the remaining lifetime down to whole seconds.
    return ttl - ceil(age)
