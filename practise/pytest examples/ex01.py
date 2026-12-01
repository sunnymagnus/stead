def process_payment(amount : int ) -> str :
    if amount <= 0 :
        raise ValueError("Invalid amount")
    return "Payment Succesfull"

def test_valid_payment() :
    assert process_payment(1000) == "Payment Succesfull"

def test_invalid_payment():
    try :
        process_payment(-100)
    except ValueError as k :
        assert str(k) == "Invalid amount"

def main():
    print(test_valid_payment())
    print(test_invalid_payment())

if __name__ == "__main__" :
    main()