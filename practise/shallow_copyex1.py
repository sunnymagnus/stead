

# Base meal combo template
combo_template = {
    "order_id": 101,                  # Top-level (immutable int)
    "customer": "Default",            # Top-level (immutable str)
    "items": ["Burger", "Fries"],     # Nested (mutable list)
    "allergies": {"Peanuts"},         # Nested (mutable set)
    "bill_split": (50, 50)            # Nested (immutable tuple)
}

# Create a shallow copy for a new customer
rahul_order =combo_template.copy()


# 1. TOP-LEVEL CHANGES (Rebinding pointers)

# Changing direct keys in rahul_order only updates rahul_order's outer dictionary.
rahul_order["order_id"] = 102
rahul_order["customer"] = "Rahul"
rahul_order["coupon"] = "SAVE20"      # Adding a brand-new top-level key


# 2. NESTED CHANGES (Mutating shared objects)

# Modifying the inner list and set alters the shared objects in memory.
rahul_order["items"].append("Coke")
rahul_order["allergies"].add("Dairy")

# Reassigning an immutable tuple creates a new tuple (acts like a top-level change)
rahul_order["bill_split"] = (100, 0)


# CHECKING THE RESULTS

print("Original Template:", combo_template)
print("Rahul's Order:    ", rahul_order)
