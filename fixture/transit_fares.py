from collections import defaultdict


def fares(rows, cap):
    paid = defaultdict(int)
    daily_paid = defaultdict(int)
    latest_paid = {}
    for rider, minute, fare in rows:
        rider_day = (rider, minute // 1440)
        if rider_day not in latest_paid or minute - latest_paid[rider_day] >= 60:
            previous = daily_paid[rider_day]
            daily_paid[rider_day] = min(cap, previous + fare)
            paid[rider] += daily_paid[rider_day] - previous
            latest_paid[rider_day] = minute
    return dict(paid)
