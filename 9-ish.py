def bank_account(balance, operation, amount):
    if operation == "deposit":
        return balance + amount
    elif operation == "withdraw":
        if amount > balance:
            return "Mablag' yetarli emas"
        return balance - amount
    else:
        return "Noto'g'ri amal"

print(bank_account(100000, "deposit", 50000))    
print(bank_account(100000, "withdraw", 30000))   
print(bank_account(100000, "withdraw", 200000))  