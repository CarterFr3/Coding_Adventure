import random

numbers = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 3, 3, 3, 3, 5, 5, 5, 5, 10, 10, 20] # Will need to figure out a way to just have the numbers as unique number. I've see something like weight but have tested much with it yet

def spin_wheel(numbers: list[int]) -> int:
    return random.choice(numbers)

print("Wheel is spinning") # just showing maybe what the outout will look like
print("...............") 
print(f"The wheel lands on: {spin_wheel(numbers)}")

# 1's will be the most shown but will be considered a loss if landed on
# 3's will either still be considered a full loss or loss half your bet
# 5's will get you 2x or 5x your bet, will need to decide that
# 10's are 10x your bet
# 20 is 20x your bet