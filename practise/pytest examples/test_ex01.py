from ex01 import process_payment

def test_valid_payment() :
    assert process_payment(1000) == "Payment Succesfull"

def test_invalid_payment():
    try :
        process_payment(-100)
    except ValueError as k :
        assert str(k) == "Invalid amount"