from collections import defaultdict


def durations(events):
    totals = defaultdict(int)
    stack = []
    previous = None
    for at, action, name in events:
        if previous is not None and at < previous:
            raise ValueError('clock regression')
        if stack:
            totals[stack[-1]] += at - previous
        if action == 'start':
            stack.append(name)
        else:
            if not stack:
                raise ValueError('span closed without a start')
            if name != stack[-1]:
                raise ValueError('closing span does not match active span')
            stack.pop()
        previous = at
    if stack:
        raise ValueError('unfinished spans')
    return dict(totals)
