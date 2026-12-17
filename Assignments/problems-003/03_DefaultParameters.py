# Learn how to give a parameter a default value, and how to pass arguments by name


# A parameter can have a default value. If the caller doesn't pass it, the default gets used.
# Example:
#
#   def say_hi(name: str, punctuation: str = "!") -> str:
#       return "Hi " + name + punctuation
#
#   say_hi("Sam")        -> "Hi Sam!"
#   say_hi("Sam", "?")   -> "Hi Sam?"


# Step 1: Finish this function so it builds a greeting
#   greet("Carter")                  -> "Hello, Carter"
#   greet("Carter", "Good morning")  -> "Good morning, Carter"
# Hint: give the greeting parameter a default value of "Hello"
# Hint: you need to change the def line itself, not just the inside

def greet(name: str, greeting: str = "Hello") -> str: # Added hello to the parameter
    ### Your code here
    return f"{greeting}, {name}" # Returns the gretting which is set to "Hello, and name being "Carter", as testing in the asserts

    ### End of your code
    return "gr" # Added gr for a placeholder as greet


assert greet("Carter") == "Hello, Carter", f"Expected 'Hello, Carter', but got {greet('Carter')!r}"
assert greet("Carter", "Good morning") == "Good morning, Carter", f"Expected 'Good morning, Carter', but got {greet('Carter', 'Good morning')!r}"
print("greet passed all tests!")


# Step 2: Finish this function so it works out the price of a meal after the tip
#   tip defaults to 0.20 (20%)
#   price_with_tip(50)             -> 60.0
#   price_with_tip(50, 0.10)       -> 55.0
#   price_with_tip(50, tip=0.0)    -> 50.0   <-- passing the argument by its NAME
# Hint: you can also call it like price_with_tip(price=50, tip=0.10) - try it out with a print!
# Hint: computers are a little bad at decimals - 50 * 1.1 gives 55.00000000000001
#       round(55.00000000000001, 2) gives 55.0, so round your answer to 2 decimal places

def price_with_tip(price: float, tip: float = 0.20) -> float:
    ### Your code here
    tip_amount = price * (tip / 1) # started with 100, didnt work, went down in the number to divide by and I guess 1 was the correct one. 
    total = price + tip_amount
    return total



    ### End of your code
    return 0.0
print(price_with_tip(price = 50, tip = 0.20))

assert price_with_tip(50) == 60.0, f"Expected 60.0, but got {price_with_tip(50)}"
assert price_with_tip(50, 0.10) == 55.0, f"Expected 55.0, but got {price_with_tip(50, 0.10)}"
assert price_with_tip(50, tip=0.0) == 50.0, f"Expected 50.0, but got {price_with_tip(50, tip=0.0)}"

print("All tests passed!")
