# Shopping System


# 1. basix closure
def create_customer(name):

    discount = 10

    def show_customer():
        print(f"Customer: {name}")
        print(f"Discount: {discount}%")

    return show_customer


print("1. BASIC CLOSURE")

customer = create_customer("Sunny")
customer()


# closure with arguments
def create_discount(discount):

    def calculate_price(price):
        final_price = price - (price * discount / 100)
        return final_price

    return calculate_price


print("\n2. CLOSURE WITH ARGUMENTS")

premium_discount = create_discount(20)

print("Original Price: 1000")
print("Final Price:", premium_discount(1000))


# closure with non local

def create_purchase_counter():

    count = 0

    def purchase():
        nonlocal count
        count += 1
        print("Total Purchases:", count)

    return purchase


print("\n3. CLOSURE WITH NONLOCAL")

customer_purchases = create_purchase_counter()

customer_purchases()
customer_purchases()
customer_purchases()


# multiple closures
def create_wallet(balance):

    def show_balance():
        print("Wallet Balance:", balance)

    return show_balance


print("\n4. MULTIPLE CLOSURES")

customer1 = create_wallet(5000)
customer2 = create_wallet(10000)

customer1()
customer2()