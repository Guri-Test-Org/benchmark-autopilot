def waves(graph, targets):
    dependencies = {}
    to_visit = list(targets)
    while to_visit:
        service = to_visit.pop()
        if service not in dependencies:
            dependencies[service] = set(graph[service])
            to_visit.extend(dependencies[service])

    pending = set(dependencies)
    result = []
    while pending:
        ready = sorted(s for s in pending if not (dependencies[s] & pending))
        if not ready:
            raise ValueError("cyclic dependency")
        result.append(ready)
        pending.difference_update(ready)
    return result
