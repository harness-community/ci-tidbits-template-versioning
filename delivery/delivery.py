"""What delivery costs, in dollars."""


def fee(kilometers):
    if kilometers <= 3:
        return 0
    return 4
