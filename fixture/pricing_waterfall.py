def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')

    tiers = tuple(tiers)
    if not tiers or tiers[-1][0] is not None:
        raise ValueError('expected a final unlimited tier')

    previous_bound = 0
    for upper, rate in tiers[:-1]:
        if rate < 0:
            raise ValueError('negative rate')
        if upper is None or upper <= previous_bound:
            raise ValueError('expected strictly increasing finite bounds')
        previous_bound = upper

    unlimited_rate = tiers[-1][1]
    if unlimited_rate < 0:
        raise ValueError('negative rate')

    cost = 0
    previous_bound = 0
    for upper, rate in tiers[:-1]:
        units = min(usage, upper - previous_bound)
        cost += units * rate
        usage -= units
        if usage == 0:
            return cost
        previous_bound = upper
    return cost + usage * unlimited_rate
