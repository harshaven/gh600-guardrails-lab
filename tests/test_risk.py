import pytest

from risk import position_size


def test_two_percent_rule():
    # 15,000 account, 2% risk = 300 USD; entry 100, stop 95 = 5 USD a share
    assert position_size(15_000, 2, 100, 95) == 60


def test_rounds_down_to_whole_shares():
    assert position_size(10_000, 1, 50, 47) == 33


@pytest.mark.parametrize("stop", [100, 105])
def test_stop_at_or_above_entry_raises(stop):
    with pytest.raises(ValueError, match="stop must be below entry"):
        position_size(15_000, 2, 100, stop)


@pytest.mark.parametrize("risk_pct", [0, -1, 5.01])
def test_risk_outside_allowed_range_raises(risk_pct):
    with pytest.raises(ValueError, match="risk_pct"):
        position_size(15_000, risk_pct, 100, 95)