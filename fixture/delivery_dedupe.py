def deliver(rows, window):
    sent = []
    last_delivered = {}
    previous_at = None
    for at, tenant, topic in rows:
        if previous_at is not None and at < previous_at:
            raise ValueError("Input timestamps must be nondecreasing")
        previous_at = at

        key = (tenant, topic)
        if key not in last_delivered or at - last_delivered[key] >= window:
            sent.append((at, tenant, topic))
            last_delivered[key] = at
    return sent
