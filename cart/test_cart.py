from cart import total


def test_small_order():
    assert total([9, 11]) == 20


def test_big_order_gets_a_discount():
    assert total([9, 11, 10, 10]) == 36
