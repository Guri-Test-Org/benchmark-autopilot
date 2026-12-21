from collections import defaultdict


def earliest(start, end, duration, capacity, units, bookings):
    if units > capacity:
        return None

    bookings = tuple(bookings)
    candidates = {start}
    candidates.update(stop for _, stop, _ in bookings if start <= stop < end)
    for at in sorted(candidates):
        until = at + duration
        if until > end:
            break

        changes = defaultdict(int)
        for booking_start, booking_end, booked_units in bookings:
            overlap_start = max(at, booking_start)
            overlap_end = min(until, booking_end)
            if overlap_start < overlap_end:
                changes[overlap_start] += booked_units
                changes[overlap_end] -= booked_units

        occupied = 0
        # Combine simultaneous arrivals and departures before checking capacity.
        for instant in sorted(changes):
            occupied += changes[instant]
            if occupied + units > capacity:
                break
        else:
            return at
    return None
