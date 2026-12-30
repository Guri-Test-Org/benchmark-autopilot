def waves(graph, targets):
    pending = set()
    to_visit = list(targets)
    while to_visit:
        service = to_visit.pop()
        if service in pending:
            continue
        pending.add(service)
        to_visit.extend(graph[service])

    result = []
    done = set()
    while pending:
        ready = sorted(s for s in pending if not (set(graph[s]) & pending))
        if not ready:
            raise ValueError("cyclic dependency")
        result.append(ready)
        done.update(ready)
        pending.difference_update(ready)
    return result
