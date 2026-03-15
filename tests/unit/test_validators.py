from app.utils.validators import validateAmount,  validateEmail

def test_validateAmount_returns_true_for_100():
    assert validateAmount(100) == True


def test_validateAmount_returns_false_for_0():
    assert validateAmount(0) is False

def test_validateAmount_returns_false_for_decimal():
    assert validateAmount(9.99) is False

def test_validateAmount_returns_false_for_null():
    assert validateAmount( None) is False


def test_validateCurrency_returns_true_for_usd():
    assert validateCurrency("USD") is True

def test_validateCurrency_returns_false_for_too_short():
    assert validateCurrency("US") is False

def test_validateCurrency_returns_false_for_usdd_too_long():
    assert validateCurrency("usdd") is False
    
def test_validateCurrency_returns_false_for_an_empty_string():
    assert validateCurrency(None) is False

def test_validateEmail_returns_true_valid_email():
    assert validateEmail("alice@example.com") is True