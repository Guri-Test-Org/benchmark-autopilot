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
        elif action == 'end':
            if not stack:
                raise ValueError('end without an active span')
            if name != stack[-1]:
                raise ValueError('end does not match the active span')
            stack.pop()
        else:
            raise ValueError('unsupported trace action')
        previous = at
    if stack:
        raise ValueError('trace ended with active spans')
    return dict(totals)
