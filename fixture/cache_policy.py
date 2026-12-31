from math import ceil


def remaining(header, age):
    """Return the remaining lifetime rounded down to whole seconds."""
    lifetimes = {}
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        key = key.lower()
        if key in ('private', 'no-store', 'no-cache'):
            return 0
        if key in ('max-age', 's-maxage'):
            if not value.isascii() or not value.isdecimal():
                return 0
            try:
                lifetimes[key] = int(value)
            except ValueError:
                return 0
    ttl = lifetimes.get('s-maxage', lifetimes.get('max-age', 0))
    age = max(0, age)
    return 0 if age >= ttl else ttl - ceil(age)
