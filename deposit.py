def deposit(balance, amount):

    if amount <= 0:
        return "Invalid amount"

    balance += amount

    return balance


print(deposit(1000, 500))