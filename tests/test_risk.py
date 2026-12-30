import pytest

from risk import position_size


def test_position_size_respects_25_percent_account_cap() -> None:
    """Limit shares to the smaller of the risk and account-value budgets."""
    # Risk allows 60 shares, but 37 shares at $100 stays within the $3,750 cap.
    assert position_size(15_000, 2, 100, 95) == 37


def test_rounds_down_to_whole_shares() -> None:
    """Round risk-based share counts down to whole shares."""
    assert position_size(10_000, 1, 50, 47) == 33


@pytest.mark.parametrize(
    ("account_usd", "risk_pct", "entry", "stop"),
    [(10_000, 0.001, 10, 9), (100, 5, 30, 29)],
)
def test_no_whole_shares_raises(
    account_usd: float, risk_pct: float, entry: float, stop: float
) -> None:
    """Reject cases where either budget cannot fund one whole share."""
    with pytest.raises(ValueError, match="position size must be at least one share"):
        position_size(account_usd, risk_pct, entry, stop)


@pytest.mark.parametrize(
    ("account_usd", "entry", "message"),
    [
        (0, 100, "account_usd"),
        (-1, 100, "account_usd"),
        (10_000, 0, "entry"),
        (10_000, -1, "entry"),
    ],
)
def test_nonpositive_account_or_entry_raises(
    account_usd: float, entry: float, message: str
) -> None:
    """Reject nonpositive account values and entry prices."""
    with pytest.raises(ValueError, match=message):
        position_size(account_usd, 2, entry, 1)


@pytest.mark.parametrize("stop", [100, 105])
def test_stop_at_or_above_entry_raises(stop: float) -> None:
    """Reject stops at or above the entry price."""
    with pytest.raises(ValueError, match="stop must be below entry"):
        position_size(15_000, 2, 100, stop)


@pytest.mark.parametrize("risk_pct", [0, -1, 5.01])
def test_risk_outside_allowed_range_raises(risk_pct: float) -> None:
    """Reject risk percentages outside the allowed range."""
    with pytest.raises(ValueError, match="risk_pct"):
        position_size(15_000, risk_pct, 100, 95)
