
cart = [
    {"name": "Apple", "price": 2, "quantity": 3},
    {"name": "Bread", "price": 4, "quantity": 1},
    {"name": "Milk", "price": 3, "quantity": 2},
]


def total_cost(cart: list[dict]) -> int:
    total = 0

    # Add up how much everything in the cart costs
    # Each item costs price * quantity
    # This problem should only require a for loop and variables

    ### Your code here
    for item in cart:
        total += item["price"] * item["quantity"]
        



    ### End of your code

    return total


expected_total = 16  # (2 * 3) + (4 * 1) + (3 * 2)
total = total_cost(cart)

assert total == expected_total, f"Expected {expected_total}, but got {total}"

print("All tests passed!")
