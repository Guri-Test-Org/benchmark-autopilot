from math import ceil


def remaining(header, age):
    max_age = 0
    shared_max_age = None
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        key = key.lower()
        if key in ('private', 'no-store', 'no-cache'):
            return 0
        if key in ('max-age', 's-maxage'):
            if not (value.isascii() and value.isdigit()):
                return 0
            try:
                ttl = int(value)
            except ValueError:
                return 0
            if key == 's-maxage':
                shared_max_age = ttl
            else:
                max_age = ttl
    ttl = shared_max_age if shared_max_age is not None else max_age
    age = max(0, age)
    if age >= ttl:
        return 0
    # Round age up so only full seconds of freshness count.
    return ttl - ceil(age)
