from collections import defaultdict


def reconcile(rows):
    """Sum the latest readings per account.

    Five-field rows (account, meter, event, revision, units) must come from
    one tenant and return totals keyed by account. Six-field rows prefix
    each reading with a tenant ID and return totals keyed by (tenant, account).
    A batch must use one row format throughout.
    """
    ledger = {}
    seen = {}
    row_size = None
    for row in rows:
        row = tuple(row)
        if len(row) not in (5, 6) or (row_size is not None and len(row) != row_size):
            raise ValueError("expected consistently sized ledger rows")
        row_size = len(row)
        account, meter, event, revision, units = row[-5:]
        account_key = (row[0], account) if row_size == 6 else account
        key = account_key, meter, event
        identity = key, revision
        if identity in seen and seen[identity] != units:
            raise ValueError("inconsistent reading")
        seen[identity] = units
        if key not in ledger or revision > ledger[key][0]:
            ledger[key] = revision, account_key, units

    totals = defaultdict(int)
    for _, account, units in ledger.values():
        totals[account] += units
    return dict(totals)
