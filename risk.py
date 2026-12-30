"""Position sizing for a practice swing-trading account."""


def position_size(
    account_usd: float,
    risk_pct: float,
    entry: float,
    stop: float,
    *,
    max_position_pct: float = 25,
) -> int:
    """Return whole shares within the risk budget and account-value cap."""
    if account_usd <= 0:
        raise ValueError("account_usd must be greater than 0")
    if entry <= 0:
        raise ValueError("entry must be greater than 0")
    if stop >= entry:
        raise ValueError("stop must be below entry")
    if risk_pct <= 0 or risk_pct > 5:
        raise ValueError("risk_pct must be greater than 0 and no more than 5")
    if not 0 <= max_position_pct <= 100:
        raise ValueError("max_position_pct must be between 0 and 100")

    risk_per_share = entry - stop
    max_loss = account_usd * risk_pct / 100
    risk_shares = int(max_loss // risk_per_share)
    position_cap_shares = int((account_usd * max_position_pct / 100) // entry)
    shares = min(risk_shares, position_cap_shares)
    if shares <= 0:
        raise ValueError("position size must be at least one share")
    return shares
