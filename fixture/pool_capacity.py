def earliest(start, end, duration, capacity, units, bookings):
    occupied = 0
    changes = {}
    for begin, stop, booked in bookings:
        if begin >= stop:
            continue
        if begin <= start < stop:
            occupied += booked
        if start < begin < end:
            changes[begin] = changes.get(begin, 0) + booked
        if start < stop < end:
            changes[stop] = changes.get(stop, 0) - booked

    available_at = start if occupied + units <= capacity else None
    for boundary, change in sorted(changes.items()):
        # A booking starting at the reservation's end does not overlap it.
        if available_at is not None and available_at + duration <= boundary:
            return available_at
        occupied += change
        if occupied + units > capacity:
            available_at = None
        elif available_at is None:
            available_at = boundary

    if available_at is not None and available_at + duration <= end:
        return available_at
    return None
