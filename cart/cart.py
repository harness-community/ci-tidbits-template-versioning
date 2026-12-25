"""Adds up an order. Orders of 30 dollars or more get 10 percent off."""


def total(prices):
    amount = sum(prices)
    if amount >= 30:
        amount = amount * 90 / 100
    return amount


def refund(paid, pizzas_late):
    if pizzas_late:
        return paid / 2
    return 0
