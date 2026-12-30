from math import ceil


def remaining(header, age):
    """Return whole seconds of freshness, rounding a positive age up."""
    ttl = 0
    shared_ttl = None
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        key = key.lower()
        if key in ('private', 'no-store', 'no-cache'):
            return 0
        if key in ('max-age', 's-maxage'):
            value = value.strip()
            if not (value.isascii() and value.isdecimal()):
                return 0
            try:
                lifetime = int(value)
            except ValueError:
                return 0
            if key == 's-maxage':
                shared_ttl = lifetime
            else:
                ttl = lifetime

    if shared_ttl is not None:
        ttl = shared_ttl
    return max(0, ttl - ceil(max(0, age)))
