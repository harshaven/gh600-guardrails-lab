"""Position sizing for a practice swing-trading account."""


def position_size(account_usd: float, risk_pct: float, entry: float, stop: float) -> int:
    """Return how many whole shares to buy so a stop-out loses at most risk_pct of the account."""
    risk_per_share = entry - stop
    max_loss = account_usd * risk_pct / 100
    return int(max_loss // risk_per_share)