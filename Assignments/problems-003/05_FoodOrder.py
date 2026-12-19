# Learn how to break a big problem into small functions that call each other


menu = {
    "burger": 8,
    "fries": 3,
    "soda": 2,
    "shake": 5,
}

order = ["burger", "fries", "soda", "fries"]


# Step 1: Return the price of one item from the menu
# If the item isn't on the menu, return 0
# Hint: you can check if a key is in a dict with: if item in menu:

def price_of(item: str, menu: dict[str, int]) -> int:
    ### Your code here
    

    if item in menu:
        return menu[item] # On first commit, I had burger hard coded so when returning in subtotal, it was taking the value of burger "8" and applying it to all times, hence giving me 32 every time
 



    ### End of your code
    return 0


assert price_of("burger", menu) == 8, f"Expected 8, but got {price_of('burger', menu)}"
assert price_of("pizza", menu) == 0, f"Expected 0, but got {price_of('pizza', menu)}"
print("price_of passed all tests!")


# Step 2: Add up the price of every item in the order
# Use your price_of function inside a for loop - don't look in the menu directly here

def subtotal(order: list[str], menu: dict[str, int]) -> int:
    total = 0

    ### Your code here
    for item in order:
        total += price_of(item, menu)
    print(total)

    ### End of your code

    return total


assert subtotal(order, menu) == 16, f"Expected 16, but got {subtotal(order, menu)}"
assert subtotal([], menu) == 0, f"Expected 0, but got {subtotal([], menu)}"
print("subtotal passed all tests!")


# Step 3: Return the amount with tax added on
# tax_rate defaults to 0.10 (10%)
# Hint: round(12.3456, 2) gives 12.35 - use it so you don't end up with numbers like 17.600000000000001

def add_tax(amount: float, tax_rate: float = 0.10) -> float:
    ### Your code here
    tip_amount = amount * (tax_rate / 1) # The same solution as problem 3
    total = amount + tip_amount
    return total
    



    ### End of your code
    return 0.0


assert add_tax(100) == 110.0, f"Expected 110.0, but got {add_tax(100)}"
assert add_tax(16) == 17.6, f"Expected 17.6, but got {add_tax(16)}"
assert add_tax(16, 0.05) == 16.8, f"Expected 16.8, but got {add_tax(16, 0.05)}"
print("add_tax passed all tests!")


# Step 4: Put it all together. This should only take 2-3 lines.
# Use subtotal and add_tax - don't redo any of the work they already do

def order_total(order: list[str], menu: dict[str, int]) -> float:
    ### Your code here
    amount = subtotal(order, menu) # calling in the subtotal function and setting it to a variable
    return add_tax(amount) 
 


    ### End of your code
    return 0.0


assert order_total(order, menu) == 17.6, f"Expected 17.6, but got {order_total(order, menu)}"
assert order_total(["shake", "shake"], menu) == 11.0, f"Expected 11.0, but got {order_total(['shake', 'shake'], menu)}"

print("All tests passed!")
