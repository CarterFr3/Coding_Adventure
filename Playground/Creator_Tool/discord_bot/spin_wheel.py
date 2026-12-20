import random

numbers = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 3, 3, 3, 3, 5, 5, 5, 5, 10, 10, 20]

def spin_wheel(numbers: list[int]) -> int:
    return random.choice(numbers)

print("Wheel is spinning")
print("...............")
print(f"The wheel lands on: {spin_wheel(numbers)}")