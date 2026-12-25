"""The pizzas we sell, and what they cost in dollars."""

PRICES = {"margherita": 9, "pepperoni": 11, "veggie": 10}


def price(pizza, large=False):
    total = PRICES[pizza]
    if large:
        total += 3
    return total
