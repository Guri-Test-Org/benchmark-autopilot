from collections import deque
from itertools import groupby


def alerts(rows, window, minimum, threshold):
    """Evaluate the rolling request budget for rows in timestamp order."""
    history = deque()
    volume = errors = 0
    result = []
    for at, buckets in groupby(rows, key=lambda row: row[0]):
        count = failed = 0
        for _, bucket_count, bucket_failed in buckets:
            if bucket_count < 0 or bucket_failed < 0 or bucket_failed > bucket_count:
                raise ValueError("invalid bucket")
            count += bucket_count
            failed += bucket_failed
        history.append((at, count, failed))
        volume += count
        errors += failed
        while history and history[0][0] <= at - window:
            _, old, bad = history.popleft()
            volume -= old
            errors -= bad
        if volume >= minimum and errors * 10000 > threshold * volume:
            result.append(at)
    return result
