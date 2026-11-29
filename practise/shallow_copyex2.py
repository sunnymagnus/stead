import __main__
def shallow_copyex(original : list[dict]) -> tuple[list[dict],list[dict]] :
    shallow_copy=original.copy() # copies the outer container                                                                    
    shallow_copy[0]["items"]=["laptop","monitor"] # nested mutable change
    shallow_copy[0]["coordinates"]=(19.0909,72.9898) # a top level change

    return original,shallow_copy
def main() :
    orders: list[dict] = [
    {
        "order_id": 1001,                          # immutable (int)
        "customer": "Asha Rao",                    # immutable (str)
        "paid": True,                              # immutable (bool)
        "coordinates": (12.9716, 77.5946),         # immutable (tuple of floats)
        "items": ["Laptop", "Mouse"],              # nested mutable (list)
    },
    {
        "order_id": 1002,                          # immutable (int)
        "customer": "Vikram Mehta",                # immutable (str)
        "paid": False,                             # immutable (bool)
        "coordinates": (19.0760, 72.8777),         # immutable (tuple of floats)
        "items": ["Keyboard"],                     # nested mutable (list)
    },]
    original, copied = shallow_copyex(orders)
    print("Original:", original)
    print("Copied:  ", copied)


if __name__ == "__main__" :
    main()