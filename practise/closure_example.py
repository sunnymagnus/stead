def create_discount(discount):
    def apply_discount(price):
        return price - (price * discount / 100)

    return apply_discount


discount_10 = create_discount(20)

print(discount_10(10))