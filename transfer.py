def transfer(sender_balance, amount):

    if amount <= 0:
        return "Invalid amount"

    if amount > sender_balance:
        return "Insufficient balance"

    sender_balance -= amount

    return sender_balance


print(transfer(5000, 1000))