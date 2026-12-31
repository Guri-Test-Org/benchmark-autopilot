def project(changes):
    seen = {}
    latest = {}
    active = {}
    for key, version, data in changes:
        revision = (key, version)
        if revision in seen:
            if seen[revision] != data:
                raise ValueError(f"Conflicting payload for {key!r} at version {version!r}")
            continue
        seen[revision] = data
        if key in latest and version < latest[key]:
            continue
        latest[key] = version
        if data is None:
            active.pop(key, None)
        else:
            active[key] = data
    return active
