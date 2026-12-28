def _merge_intervals(intervals):
    merged = []
    for left, right in sorted(intervals):
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    outages = _merge_intervals((max(a, start), min(b, end)) for a, b in outages)
    maintenance = _merge_intervals(maintenance)
    result = 0
    for left, right in outages:
        lost = right - left
        for c, d in maintenance:
            lost -= max(0, min(d, right) - max(c, left))
        result += lost
    return result
