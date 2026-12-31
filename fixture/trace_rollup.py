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
            if not stack or stack[-1] != name:
                raise ValueError(f'unexpected close for span {name!r}')
            stack.pop()
        previous = at
    if stack:
        raise ValueError(f'unclosed span {stack[-1]!r}')
    return dict(totals)
