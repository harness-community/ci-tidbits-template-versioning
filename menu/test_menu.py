from menu import price


def test_small_pizza():
    assert price("margherita") == 9


def test_large_pizza():
    assert price("pepperoni", large=True) == 14
