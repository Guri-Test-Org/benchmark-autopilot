from collections import defaultdict


def delta(local, remote):
    added = set(local) - set(remote)
    uploads = {p for p in local if local[p] != remote.get(p)}
    removed = set(remote) - set(local)
    moves = []
    added_by_metadata = defaultdict(list)
    removed_by_metadata = defaultdict(list)
    for path in added:
        added_by_metadata[local[path]].append(path)
    for path in removed:
        removed_by_metadata[remote[path]].append(path)
    for metadata, targets in added_by_metadata.items():
        sources = removed_by_metadata.get(metadata, ())
        if len(targets) == len(sources) == 1:
            source = sources[0]
            target = targets[0]
            removed.remove(source)
            uploads.remove(target)
            moves.append((source, target))
    return sorted(uploads), sorted(removed), sorted(moves)
