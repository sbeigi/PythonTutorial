def apply_discounts(amount, rules=None, *, minimum=0):
    if rules is not None:
        for rule in rules:
            amount = rule(amount)

    return max(amount, minimum)


def ten_percent_off(amount):
    return amount - amount // 10


def subtract_500(amount):
    return amount - 500


if __name__ == "__main__":
    print(apply_discounts(10_000, [ten_percent_off, subtract_500]))
    print(apply_discounts(10_000, [subtract_500, ten_percent_off]))
    print(apply_discounts(200, [subtract_500], minimum=100))
