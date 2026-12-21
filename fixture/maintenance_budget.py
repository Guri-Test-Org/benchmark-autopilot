def _merged_intervals(start, end, intervals):
    merged = []
    for left, right in sorted((max(a, start), min(b, end)) for a, b in intervals):
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    planned = _merged_intervals(start, end, maintenance)
    result = 0
    for left, right in _merged_intervals(start, end, outages):
        lost = right - left
        for c, d in planned:
            if d <= left:
                continue
            if c >= right:
                break
            lost -= min(d, right) - max(c, left)
        result += lost
    return result
