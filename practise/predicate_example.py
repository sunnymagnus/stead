
# PREDICATES IN PYTHON

products = [
    {"name": "Laptop", "price": 50000, "stock": 5},
    {"name": "Mouse", "price": 500, "stock": 0},
    {"name": "Keyboard", "price": 12000, "stock": 3},
    {"name": "USB Cable", "price": 1500, "stock": 10},
    {"name": "Monitor", "price": 200, "stock": 15}
]


# 1. Normal Function Predicate

def is_available(product : dict ) -> bool :
    return product["stock"] > 0


print("1. Normal Function Predicate:")
print(is_available(products[0]))


# 2. Lambda Predicate
is_expensive = lambda product: product["price"] > 1000

print("\n2. Lambda Predicate:")
print(is_expensive(products[0]))


# 3. Predicate with filter()
available_products = list(
    filter(is_available, products)
)

print("\n3. Filter Predicate:")
print(available_products)


# 4. Predicate with any()
has_expensive_product = any(
    product["price"] > 40000 for product in products
)

print("\n4. Any Predicate:")
print(has_expensive_product)


# 5. Predicate with all()
all_products_available = all(
    is_available(product) for product in products
)

print("\n5. All Predicate:")
print(all_products_available)


# result in list
low_price_products = [
    product for product in products
    if product["price"] < 1000
]

low_price = lambda x : x["price"]<=1000 
print(any(
    low_price for x in products
))

print("\n6. List Comprehension Predicate:")
print(low_price_products)

