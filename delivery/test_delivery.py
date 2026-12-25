from delivery import fee


def test_close_by_is_free():
    assert fee(2) == 0


def test_far_away_costs_four():
    assert fee(8) == 4
