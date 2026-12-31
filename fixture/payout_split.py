from fractions import Fraction


def split(amount, weights):
    if amount < 0 or not weights or min(weights.values()) <= 0:
        raise ValueError('invalid settlement')
    weights = {
        k: w if isinstance(w, int) else Fraction(w) for k, w in weights.items()
    }
    total = sum(weights.values())
    shares = {k: divmod(amount * w, total) for k, w in weights.items()}
    result = {k: quotient for k, (quotient, _) in shares.items()}
    residual = amount - sum(result.values())
    order = sorted(shares, key=lambda k: (-shares[k][1], k))
    for k in order[:residual]:
        result[k] += 1
    return result
