### Balance

# TODO:Balance Check, *Recent Transactions

balance = 100 # Starting balance

def check_balance(current_balance: int) -> int:
    print(f"Current balance: ${current_balance:.2f}")



def add_money(balance: int)-> int:
    add_money = int(input("Add: "))
    if balance < 101: # Making it so if the balance is greater than 100 then you can not add more money
        balance += add_money
    return balance

print(add_money(balance))