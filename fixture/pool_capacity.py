def earliest(start, end, duration, capacity, units, bookings):
    if start + duration > end:
        return None

    changes = {}
    for begin, stop, count in bookings:
        begin, stop = max(begin, start), min(stop, end)
        if begin < stop:
            changes[begin] = changes.get(begin, 0) + count
            changes[stop] = changes.get(stop, 0) - count

    candidate = start
    occupied = changes.pop(start, 0)
    changes.setdefault(end, 0)
    for at, change in sorted(changes.items()):
        # The current occupancy holds up to, but does not include, at.
        if occupied + units > capacity:
            candidate = at
        elif candidate + duration <= at:
            return candidate
        occupied += change
    return None
