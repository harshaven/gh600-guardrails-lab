from risk import position_size


def test_two_percent_rule():
    # 15,000 account, 2% risk = 300 USD; entry 100, stop 95 = 5 USD a share
    assert position_size(15_000, 2, 100, 95) == 60


def test_rounds_down_to_whole_shares():
    assert position_size(10_000, 1, 50, 47) == 33