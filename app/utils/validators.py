def validateAmount(amount):
    if not isinstance(amount,int):
        return False
    return amount > 0
    

def validateCurrency(currency):
    return currency =="USD" 

def validateEmail(email):
    pass
print(validateAmount(9))

print(isinstance(None,int))
