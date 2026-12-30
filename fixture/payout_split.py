def split(amount, weights):
    if (
        not isinstance(amount, int)
        or amount < 0
        or not weights
        or not all(isinstance(w, int) and w > 0 for w in weights.values())
    ):
        raise ValueError('invalid settlement')
    total = sum(weights.values())
    shares = {k: divmod(amount * w, total) for k, w in weights.items()}
    result = {k: quotient for k, (quotient, _) in shares.items()}
    residual = amount - sum(result.values())
    order = sorted(result, key=lambda k: (-shares[k][1], k))
    for k in order[:residual]:
        result[k] += 1
    return result
