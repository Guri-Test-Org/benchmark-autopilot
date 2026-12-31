from collections import defaultdict


def reconcile(rows):
    """Return totals by (tenant, account) for six-field rows starting with tenant.

    Single-tenant callers can use (account, meter, event, revision, units)
    rows to get totals by account. A batch must use one format throughout.
    """
    ledger = {}
    seen = {}
    scope_size = None
    for *scope, meter, event, revision, units in rows:
        if len(scope) not in (1, 2):
            raise ValueError("expected five or six fields per reading")
        if scope_size is None:
            scope_size = len(scope)
        elif scope_size != len(scope):
            raise ValueError("cannot mix readings with and without a tenant")

        key = tuple(scope), meter, event
        identity = key, revision
        if identity in seen and seen[identity] != units:
            raise ValueError("inconsistent reading")
        seen[identity] = units
        if key not in ledger or revision > ledger[key][0]:
            ledger[key] = revision, units

    totals = defaultdict(int)
    for (scope, _, _), (_, units) in ledger.items():
        totals[scope[0] if scope_size == 1 else scope] += units
    return dict(totals)
